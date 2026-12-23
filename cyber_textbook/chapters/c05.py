# -*- coding: utf-8 -*-
"""Глава 5. Windows и Active Directory."""

META = dict(
    num=5,
    accent="purple",
    diagrams=[
        ("ch05_adtree.png", "Лес, домен, OU, объекты"),
        ("ch05_kerberos.png", "Kerberos: TGT, TGS, сервисные билеты"),
        ("ch05_ad.png", "Аутентификация: локальная vs доменная"),
        ("ch05_adattacks.png", "Атаки на AD: Kerberoasting, PtH, DCSync"),
    ],
    lead="В корпоративной сети Windows живёт в Active Directory: централизованная аутентификация, группы, политики. Понимание AD — ключ и к защите, и к пост-эксплуатации: большинство реальных инцидентов — это компрометация учётки в домене.",
    sections=[
        ("Структура AD", [
            ("p", "Лес содержит домены; домен — это база объектов Directory: пользователи, группы, компьютеры, OU (организационные единицы). GPO (Group Policy) применяет политики: сложность паролей, запуск скриптов, ограничения входа. SID уникально идентифицирует учётную запись; SPN нужен сервисам для регистрации в Kerberos."),
            ("p", "Права в AD наследуются и могут быть тонко настроены (ACE, delegated control). Опасная привычка админов — «AdminCount=0 для всех»: тогда любая учётка может менять любую."),
        ]),
        ("Kerberos", [
            ("p", "Kerberos выдаёт билеты: TGT (ticket granting ticket) от KDC, затем TGS для конкретного сервиса. Билет ограничен по времени — рассинхронизация часов ломает аутентификацию. Kerberoasting запрашивает сервисный билет на SPN и взламывает его офлайн; AS-REP roasting бьёт по учёткам без pre-authentication."),
            ("callout", "warn", "Слабый пароль сервисной учётки crackable за часы. Требование: 25+ символов, managed service accounts (gMSA), ротация."),
        ]),
        ("Атаки и защита", [
            ("p", "Pass-the-Hash: NTLM-хеш уже достаточен для аутентификации — защищайся Credential Guard и ограничением локальных админов. DCSync имитирует репликацию контроллера домена и выкачивает хеши — контролируй права репликации. Golden/Silver билеты подделывают TGT — храни и ротируй secret KRBTGT (двойной сброс)."),
            ("code", "Get-ADUser -Filter * -Properties LastLogonDate\nnet user /domain\nklist    # Kerberos-билеты текущей сессии\nwhoami /groups"),
        ]),
        ("PowerShell для безопасника", [
            ("p", "PowerShell управляет всем: Get-Process, Get-NetTCPConnection, Get-Member для инспекции объектов, Invoke-Command (WinRM) для удалённого исполнения. Политики выполнения (ExecutionPolicy) — гигиена, а не защита: обходятся за минуты. Атаки на PowerShell (amshell bypass, fileless) — причина писать детекты в SIEM."),
        ]),
    ],
)
