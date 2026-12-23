# -*- coding: utf-8 -*-
"""Глава 13. SOC, Blue Team и работа с инцидентами."""

META = dict(
    num=13,
    accent="blue",
    diagrams=[
        ("ch13_tiers.png", "Тиры аналитиков SOC"),
        ("ch13_picerl.png", "Жизненный цикл инцидента: PICERL"),
        ("ch13_siem.png", "Как SIEM превращает логи в алерты"),
        ("ch13_sigma.png", "Sigma: вендор-независимый синтаксис правил"),
        ("ch13_metrics.png", "Ключевые метрики SOC"),
    ],
    lead="SOC — это операционный центр наблюдения: люди, процессы и технологии, которые 24/7 ищут, подтверждают и тушат инциденты. Blue team учится мыслить процессами: алерт — не новость, а триггер пайплайна.",
    sections=[
        ("Тиры SOC", [
            ("p", "T1 (аналитик) делает первичный триаж: фильтр шума, проверка легитимности, эскалация. T2 (responder) расследует инцидент и содержит его. T3 (hunter/эксперт) ищет скрытые угрозы (threat hunting), занимается форензикой и улучшает детекты. Grow-путь: T1 → T2 → T3 → architect."),
        ]),
        ("Жизненный цикл инцидента", [
            ("p", "PICERL: Preparation (playbooks, обучение), Identification (алерт, валидация), Containment (изоляция, блокировка), Eradication (удаление следов атакера), Recovery (возврат в строй), Lessons Learned (post-mortem). Самая дорогая ошибка — пропустить последнюю фазу: без выводов инциденты повторяются."),
        ]),
        ("SIEM и детекты", [
            ("p", "SIEM собирает, нормализует и коррелирует: источники → коллекция → парсинг → правила → алерт. Правило Sigma описывает детект вендор-независимо и компилируется под конкретную платформу (Elastic, Splunk, QRadar). Плохие логи = бесполезные правила: Garbage in, garbage out."),
            ("code", "# пример Sigma-правила: подозрительный PowerShell\ntitle: Suspicious PowerShell Encoded Command\nlogsource:\n    category: process_creation\n    product: windows\ndetection:\n    selection:\n        Image|endswith: 'powershell.exe'\n        CommandLine|contains: '-enc'\n    condition: selection\nlevel: high"),
        ]),
        ("Метрики и playbooks", [
            ("p", "MTTD (время обнаружения), MTTR (время реакции), FP rate (ложные срабатывания), покрытие MITRE ATT&CK. Playbook — пошаговый сценарий действий: «если алерт X, то сделать Y, эскалировать Z». Playbook без метрик — вера; метрики без playbook — отчётность."),
            ("callout", "remember", "Задача SOC — не «поймать хакера», а сократить время жизни атаки в инфраструктуре. Каждая минута MTTD — это минуты, которые атакующий проводит незамеченным."),
        ]),
    ],
)
