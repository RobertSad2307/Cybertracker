# -*- coding: utf-8 -*-
"""Модуль 2: инфраструктура и защита (Уроки 7-12)."""

LESSON_7 = {
"title": "Урок 7. Веб-приложения и OWASP Top 10",
"time": "5–6 недель",
"goal": "Понять, как устроены веб-приложения (клиент-сервер, HTTP, БД, backend), знать и уметь находить/закрывать основные классы веб-уязвимостей из OWASP Top 10. Освоить Burp Suite, браузёрские devtools, SQLmap, базовый веб-фаззинг.",
"topics": [
 ("7.1 Как работает веб","HTTP-запрос/ответ (методы, статусы, заголовки, cookies, сессии). Клиент → DNS → CDN/WAF → балансировщик → веб-сервер (nginx/apache) → приложение (backend) → БД. Что где происходит и где ломается безопасность."),
 ("7.2 OWASP Top 10 (2021)","A01 Broken Access Control, A02 Cryptographic Failures, A03 Injection, A04 Insecure Design, A05 Security Misconfiguration, A06 Vulnerable Components, A07 Auth Failures, A08 Integrity Failures, A09 Logging Failures, A10 SSRF. Для каждого: пример атаки + как найти + как закрыть."),
 ("7.3 Инъекции","SQL-инъекции (union, blind, time-based), XSS (reflected/stored/DOM), command injection, LDAP/XML injection. Payload'ы, фильтры, prepared statements, экранирование. Burp Repeater для ручной проверки."),
 ("7.4 Управление доступом","IDOR (不安全ное прямое сравнение), horizontal/vertical privilege escalation, broken function-level access control. JWT: структура (header.payload.signature), где хранится, как истечкает, алгоритмическая атаки (none, key confusion). Сессии vs токены."),
 ("7.5 Аутентификация и сессии","Cookie флаги (HttpOnly, Secure, SameSite), CORS (почему «*» опасно), CSRF токены, password reset flows, rate limiting, MFA. Как устроить безопасную форму: от валидации на бэке до hash-存储 паролей."),
 ("7.6 Инструменты","Burp Suite Community/Pro (proxy, repeater, intruder, decoder), браузер DevTools (Network, Console, Sources), sqlmap, ffuf/gobuster (фаззинг путей), wfuzz, nuclei (шаблоны CVE), Nikto. Что каждый умеет и когда применять."),
 ("7.7 Безопасная разработка","Валидация ввода (allowlist, не denylist), параметризованные запросы, least privilege для БД-юзера, error handling (не палить стектрейсы), security headers (CSP, HSTS, X-Frame-Options), dependency scanning ( Dependabot, Snyk)."),
],
"cheatsheet": [
 ("Burp: перехват","Proxy → Intercept ON →浏览器行动作 →看的请求 → Forward/Drop/Repeater"),
 ("SQLi проверка","' OR 1=1-- · ' OR '1'='1 · sqlmap -u 'http://site/item?id=1' --batch --dbs"),
 ("XSS проверка","<script>alert(1)</script> · <img src=x onerror=alert(1)> · DOM: location.hash"),
 ("Фаззинг путей","ffuf -w wordlist.txt -u http://site/FUZZ · gobuster dir -u http://site -w wordlist.txt"),
 ("Сканер уязвимостей","nuclei -u http://site -t cves/ · nikto -h http://site"),
 ("JWT Decode","jwt.io · base64 -d <<< '<payload>' | jq . · python -c 'import jwt;print(jwt.decode(t,verify=False)'"),
 ("Заголовки безопасности","curl -sI https://site | grep -iE 'strict-transport|content-security|x-frame|x-content-type'"),
 ("CORS проверка","curl -s -H 'Origin: http://evil.com' -D- https://site/api | grep -i access-control"),
],
"practice": [
 "Упражнение 7.1. Поставь уязвимое приложение: DVWA (Damn Vulnerable Web App) или OWASP Juice Shop в Docker. Пройди все модули DVWA (low → high → impossible), фиксируя payload'ы.",
 "Упражнение 7.2. Burp Suite: настрой перехват HTTPS (установи CA в браузер), перехвати свой запрос к Juice Shop, измени цену/ID в Repeater, повтори 10 раз с разными ID (IDOR). Задокументируй.",
 "Упражнение 7.3. Найди SQL-инъекцию вручную в DVWA (low): закрой кавычкой, найди число колонок (ORDER BY), вытащи таблицы через UNION. Затем автоматизируй sqlmap. Сравни: что дал ручной поиск, что sqlmap.",
 "Упражнение 7.4. Фаздинг: ffuf по словарю (SecLists common.txt) найди скрытые страницы своего Juice Shop. Найди admin-панель, попытайся обойти аутентификацию (default creds, SQLi в login).",
 "Упражнение 7.5. JWT: сгенерируй токен (jwt.io), подмени payload (role: admin), подпиши своим ключом (algorithm=none или HS256 с подбором секрета). Проверь на приложении с уязвимой JWT-библиотекой.",
 "Упражнение 7.6. Напиши отчёт по уязвимостям своего приложения: уязвимость → CWE → payload → как исправить (код). Это твой первый пентест-отчёт — сохрани в портфолио.",
],
"quiz": [
 ("SQL-инъекция возможна, если используется prepared statement с параметрами.","Неверно","При正确的 параметризации SQLi через данные невозможна (отделены от кода запроса). Но возможна через second-order injection, если данные потом конкатенируются в другой запрос. Параметризация — не панацея, а база."),
 ("XSS и CSRF — это одно и то же.","Неверно","XSS — внедрение скрипта в страницу жертвы (крадёт сессию/действует от её имени). CSRF — принуждение браузера жертвы к нежелательному действию на сайте, где она аутентифицирована (использует cookie). Разные атаки, разная защита (CSP/экранирование vs CSRF-токены/SameSite)."),
 ("Cookie с флагом HttpOnly недоступна для JavaScript.","Верно","HttpOnly запрещает document.cookie reading — защита от кражи сессии через XSS. Но XSS всё равно может действовать от имени юзера (fetch с его cookie). Поэтому HttpOnly + CSP + SameSite=Strict/Lax в связке."),
 ("CORS policy «Access-Control-Allow-Origin: *» безопасна.","Частично","* разрешает любой origin читать ответ. Без credentials — терпимо для публичных API. С credentials (cookies) * запрещён браузерами, но if Access-Control-Allow-Credentials: true + echo Origin → дыра. Никогда не reflect Origin без allowlist."),
 ("IDOR — это уязвимость уровня приложения (broken access control).","Верно","IDOR (Insecure Direct Object Reference) = отсутствие проверки прав на объект: меняешь /api/orders/123 → /orders/124 и читаешь чужое. Лечится проверкой владельца на бэке, а не скрытием ID (security by obscurity не работает)."),
 ("JWT подписан — значит безопасен.","Неверно","Подпись защищает от подмены, но: algorithm=none атака (если библиотека принимает), слабый секрет для HS256 (брутфорс), истёкший токен без проверки exp, хранение в localStorage (XSS крадёт). JWT — не «безопасен сам по себе», а часть системы."),
 ("Валидация на фронтенде достаточна для защиты.","Неверно","Фронтенд-валидация — UX, не безопасность. Все данные приходят с клиента и подменяются (Burp, curl). Валидация и авторизация — только на бэкенде. «Доверять клиенту» = дыра."),
 ("Security заголовок CSP блокирует XSS полностью.","Частично","CSP сильно сужает поверхность (inline scripts, eval, чужие источники), но обходится (nonce, strict-dynamic, CSP bypass через JSONP/загрузку скриптов). CSP — слой, не единственная защита. Экранирование вывода + параметризация — база."),
],
"resources": ["OWASP Top 10 docs + OWASP Testing Guide (бесплатно).","Практика: DVWA, Juice Shop, PortSwigger Web Security Academy (бесплатный, отличный).","Burp Suite Community — ставь и используй ежедневно с урока 7.","Словари: SecLists (github danielmiessler/SecLists)."]
}

LESSON_8 = {
"title": "Урок 8. Наступательная безопасность: разведка и сканирование",
"time": "4 недели · только свои лаборатории!",
"goal": "Освоить методологию пентеста: OSINT, сканирование, enumeration. Научиться проводить разведку так, как это делает реальный атакующий, и понимать, как защитник это детектит. ЖЁСТКОЕ ПРАВИЛО: атаки только на свои ВМ и разрешённые платформы (TryHackMe, HackTheBox, HTB labs).",
"topics": [
 ("8.1 Методология пентеста","Этапы: разведка → сканирование → enumeration → эксплуатация → поддержание доступа → отчёт. PTES, OSSTMM, Cyber Kill Chain. Почему методология важнее «хаков»: воспроизводимость, отчёт, легальность."),
 ("8.2 OSINT (разведка по открытым источникам)","whois, dig, theHarvester, recon-ng, Maltego, Shodan, Censys, HaveIBeenPwned, Google dorking. Социальная инженерия (обзорно): как собирают информацию о компании для целевой атаки. Что留下 следы и как защититься."),
 ("8.3 Сканирование сети","nmap: scan techniques (-sS SYN, -sT connect, -sU UDP, -sA ACK, -sV service, -O OS, -A aggressive), timing templates, service/scan scripts (NSE). Firewalls/IDS evasion (fragment, decoy, spoof). Что видит защитник в логах при скане."),
 ("8.4 Enumeration сервисов","SMB (smbclient, enum4linux, CrackMapExec), SNMP (snmpwalk), LDAP (ldapsearch), RDP (nmap --script rdp-enum-encryption), FTP/SMTP/POP3 баннеры. Как из «открытого порта» получить учётки/домен/структуру."),
 ("8.5被动 reconnaissance vs активное","Пассивно: Shodan, Censys, certificate transparency logs (crt.sh), пассивный DNS. Активно: nmap, enum. Что нельзя делать без письменного разрешения (законы: в РФ — ст. 272–274 УК РФ). Границы: только своё / разрешённое."),
 ("8.6 Управление разведкой","Заметки: Obsidian/CherryTree, структурирование по хостам/сервисам/учёткам. Скриншоты, pcap, выводы команд. Чек-лист перед атакой: есть ли разрешение? скоуп? окно? emergency contact?"),
],
"cheatsheet": [
 ("Кто управляет доменом","whois domain.ru · dig domain.ru ANY · crt.sh?domain=domain.ru (cert transparency)"),
 ("Поиск по Shodan","shodan search 'org:\"Company\"' · shodan host <ip> · censys.io (поиск сертификатов/хостов)"),
 ("Сбор subdomain","subfinder -d domain.ru · amass enum -d domain.ru · assetfinder · httpx -silent (живые)"),
 ("Скан хоста","nmap -p- --min-rate 1000 ip (все порты) · nmap -sV -sC ip (версии+скрипты) · nmap -A ip (агрессивно)"),
 ("SMB enum","smbclient -L //ip -N · enum4linux -a ip · crackmapexec smb ip -u '' -p ''"),
 ("SNMP","snmpwalk -v2c -c public ip · onesixtyone (brute community)"),
 ("Google dorking","site:target.com inurl:admin · filetype:pdf site:target.com · intitle:\"index of\""),
 ("Учётки изHaveIBeenPwned","hibp-api (haveibeenpwned.com/breach) — проверка утечек паролей домена"),
],
"practice": [
 "Упражнение 8.1. Пройди TryHackMe «Pre-Security» + «Intro to Offensive Security» (бесплатно). Заверши всё в其 лаборатории, не на реальных сайтах.",
 "Упражнение 8.2. OSINT на свой домен (купи дешёвый .ru на 99₽ или используй поддомен своего проекта): whois, crt.sh, Shodan, subfinder. Составь карту атаки: какие поддомены, какие IP, что торчит в интернет.",
 "Упражнение 8.3. nmap по своей ВМ-мишени (Metasploitable в VirtualBox): все TCP-порты, версии сервисов, NSE-скрипты. Сравни с тем, что показал Shodan по твоему публичному IP.",
 "Упражнение 8.4. Enumeration SMB: CrackMapExec по своей Windows-ВМ в домене (из урока 5): null session, список share, пользователи. Запиши, какие Event ID появились на DC.",
 "Упражнение 8.5. Напиши разведывательный отчёт по «компании» (свой домен + поддомены): активные хосты, открытые порты, версии, потенциальные точки входа. Это черновик пентест-отчёта.",
 "Упражнение 8.6 (этика). Прочитай УК РФ ст. 272–274 (НПД, неправомерный доступ). Напиши 10 правил «когда можно тестировать чужую сеть» (письменное разрешение, скоуп, окно, emergency stop). Храни в портфолио — покажет зрелость.",
],
"quiz": [
 ("Никто не пострадает, если сканировать чужую сеть «аккуратно».","Неверно","Скан чужой сети без разрешения — неправомерный доступ/нарушение безопасности (ст. 272–274 УК РФ, аналогично в других странах). «Аккуратно» не легализует. Разрешение должно быть письменным, со скоупом и окном."),
 ("SYN-скан (-sS) не создаёт полного TCP-соединения и потому тише.","Частично","SYN-скан отправляет SYN, получает SYN-ACK, не отправляет ACK (RST) — полноценное соединение не устанавливается, меньше следов в app-логах. Но IDS/IPS всё равно видит аномалию, а SYN-flood может уронить старый сервис. «Тише» ≠ «незаметно»."),
 ("Shodan показывает уязвимости хоста.","Неверно","Shodan индексирует баннеры портов (what's running), не уязвимости. Уязвимости — это уже твоя интерпретация + проверка (nmap NSE, nuclei). Shodan — разведка, не сканер уязвимостей."),
 ("Сертификаты прозрачности (crt.sh) помогают в разведке поддоменов.","Верно","Каждый публичный TLS-сертификат логируется в CT. crt.sh?domain=x показывает все выпущенные сертификаты → поддомены, которые владелец мог забыть. Пассивная разведка без скана."),
 ("Enumeration SMB через null session возможна всегда.","Неверно","Null session (gUEST, пустой логин) работает только если настроен (RestrictAnonymous = 0, «Сетевой доступ: гости»). Modern Windows по умолчанию ограничивает. Это уже hardened-конфигурация, и атакующий ищет обход (SMB signing, LDAP bind)."),
 ("NSE-скрипты nmap — это эксплойты.","Неверно","NSE — скрипты разведки/проверки (banner, version, vuln check), но не полноценные эксплойты. Эксплойты — в Metasploit/ExploitDB. Смешивать нельзя: NSE может «положить» хрупкий сервис, эксплойт — целенаправлен."),
 ("Пентест можно начинать, если «сайт выглядит уязвимым».","Неверно","Только с письменным разрешением (scope, rules of engagement, emergency contact). «Выглядит уязвимым» = не разрешение. Начал без договора — ст. 272 УК РФ. Этично: всегда сначала бумага."),
 ("OSINT — это только поиск в Google.","Неверно","OSINT шире: whois, DNS, cert transparency, Shodan/Censys, соцсети (LinkedIn, Habr Carier), утечки (HIBP), репозитории (GitHub secrets), job-сайты (stack target'а). Google — только один источник из десятков."),
],
"resources": ["TryHackMe: Pre-Security, Intro to Offensive Security, Junior Penetration Tester (бесплатно/дёшево).","HackTheBox: Starting Point → easy machines (после THM).","Книга: «The Web Application Hacker's Handbook» (главы про разведку).","Своя лаборатория: VirtualBox + Metasploitable + свои ВМ. Снэпшоты перед каждым экспериментом."]
}

LESSON_9 = {
"title": "Урок 9. Эксплуатация и пост-эксплуатация: Metasploit, привилегии, латеральное перемещение",
"time": "5–6 недель · только лаборатории",
"goal": "Освоить процесс получения и закрепления доступа: exploitation (Metasploit, ручные эксплойты), privilege escalation (Linux/Windows), латеральное перемещение, persistence, cleanup. Понять, как это детектится защитником.",
"topics": [
 ("9.1 Эксплуатация сетевых сервисов","Metasploit Framework: msfconsole, modules (auxiliary/scanner, exploit/multi, post), payload'ы (windows/meterpreter, linux/x64), handlers, encoding (обход антивирусов — концепт). Ручные эксплойты из ExploitDB: чтение, адаптация, запуск в изоляции."),
 ("9.2 Privilege escalation Linux","Ядро (kernel exploits — устарели, но concept), SUID-файлы, sudo misconfig (GTFOBins), cron jobs, writable paths, capabilities, docker group escape. LinEnum/LinPEAS для автоматизации. GTFOBins — шпаргалка «как использовать бинарь для sudo/shell»."),
 ("9.3 Privilege escalation Windows","Учётки (local/admin), сервисы с unquoted path, слабые права, AlwaysInstallElevated, PowerShell Constrained Language bypass, token manipulation, LAPS. WinPEAS, BeRooting. Понимание, почему в enterprise это сложнее (LAPS, Credential Guard, tier model)."),
 ("9.4 Латеральное перемещение","Pass-the-Hash, Pass-the-Ticket, SMB exec (psexec, wmiexec), PS remoting, RDP, SSH keys, AD CS (ESC attacks). Как атакующий движется от одной ВМ к другим. Сегментация сети как защита."),
 ("9.5 Persistence (закрепление)","Backdoor'ы: cron, systemd, registry Run keys, service, SSH authorized_keys, Golden Ticket, Skeleton Key. Cleanup: откат изменений, удаление артефактов. Why persistence matters для red team и detection для blue."),
 ("9.6 Пост-эксплуатация и exfiltration","Сбор данных (kiwi/mimikatz, lsass dumps), exfil (DNS/HTTP tunneling, шифрование), cleanup логов (что реально можно, что нет). Pivot/tunneling (chisel, ligolo, ssh -R/-L, proxychains). Отчёт: что найдено, как попал, как исправить."),
],
"cheatsheet": [
 ("Metasploit basics","msfconsole → search <cve> → use 0 → set RHOSTS ip → set PAYLOAD → exploit → session -1"),
 ("Meterpreter","sessions -l · sessions -i 1 · sysinfo · getsystem · hashdump · portfwd · background"),
 ("Linux privesc","LinPEAS.sh · find / -perm -4000 2>/dev/null · sudo -l · cat /etc/passwd · GTFOBins (gtfobins.github.io)"),
 ("Windows privesc","WinPEAS.exe · whoami /priv · services · alwaysinstallelevated · token privileges (SeImpersonatePrivilege)"),
 ("Pass-the-Hash","psexec -p <hash> ip · wmiexec -hashes :<hash> ip · crackmapexec smb ip -u admin -H <hash>"),
 ("Латеральное перемещение","ssh -L 8080:target:80 user@pivot · chisel server/client · proxychains nmap · ssh -R"),
 ("Persistence Linux","crontab -e · systemctl enable backdoor · echo 'ssh-rsa ...' >> ~/.ssh/authorized_keys"),
 ("Сбор данных","mimikatz (sekcsa::noop) · procdump -ma lsass · grep -r password /var/log"),
],
"practice": [
 "Упражнение 9.1. Metasploit: найди Metasploitable 2 (VulnHub), просканируй (nmap), найди уязвимый сервис (vsftpd 2.3.4 backdoor или msfadmin). Эксплуатируй через msfconsole, получи Meterpreter session. Задокументируй каждый шаг.",
 "Упражнение 9.2. Privilege escalation Linux: в своей Ubuntu-ВМ найди SUID-файл (find / -perm -4000), используй его для получения root (например, через bash -p или vim). Запиши вектор + как бы ты закрыл (убрать SUID, обновить).",
 "Упражнение 9.3. Privilege escalation Windows: на своей доменной ВМ (урок 5) найди путь к admin: слабая служба, unquoted path, или LAPS-обход. Получи SYSTEM. Задокументируй Event ID, которые бы увидел blue team.",
 "Упражнение 9.4. Латеральное перемещение: из «жертвы» (Windows-клиент) Pass-the-Hash на сервер ВМ. Используй psexec/wmiexec из Impacket. Нарисуй схему движения: ВМ1 → ВМ2 → DC. Какие логи остались на каждом шаге?",
 "Упражнение 9.5. Persistence: закрепись в Linux-ВМ (cron + ssh key), в Windows (service + registry Run). Затем полностью откати (cleanup) и проверь, что следов не осталось (autoruns, chkrootkit).",
 "Упражнение 9.6. Финальный отчёт модуля: «Пентест контура» — схема сети, найденные уязвимости (CVE/CWE), путь атаки, рекомендации по защите. 10–15 страниц, со скриншотами. В портфолио.",
],
"quiz": [
 ("Metasploit payload всегда обходит антивирус.","Неверно","AV/EDR детектит известные signature'ы. Нужны encoding, шифрование, custom payload, либо обход (AMSI bypass, direct syscalls). «MSF всегда проходит» — миф; в enterprise это шум, по которому алертит SOC."),
 ("SUID-файл root:root с rws allows любой пользователь получить root.","Опасное утверждение","SUID root + исполняемый бинарь, который НЕ проверяет ввод (например, устаревшая копия, или writeable by user) → да. Но современные SUID (passwd, sudo) безопасны: они делают только свою работу. Опасность — кастомные SUID с уязвимой логикой или writable SUID. Never chmod +s наобumble."),
 ("Pass-the-Hash работает против Kerberos.","Неверно","PtH — это NTLM-атака (хэш как «пароль»). Kerberos использует билеты (TGT/TGS), там Pass-the-Ticket. В чистой Kerberos-среде PtH не сработает на доменные учётки (но может на локальных, если NTLM разрешён)."),
 ("Латеральное перемещение легко полностью скрыть.","Неверно","Даже «чистый» red team оставляет следы: Event ID 4624 (логон типа 3), 4624/4648 (explicit creds), сетевые соединения, Sysmon, EDR телеметрия. Цель — не «ноль следов», а «медленно и в шум» (living-off-the-land, RDP вместо psexec)."),
 ("GTFOBins — это список уязвимостей CVE.","Неверно","GTFOBins — каталог «легитимных бинарей, которые можно использовать для sudo/shell/file transfer» при ошибочной конфигурации sudo/SUID. Это не CVE, а technique reference. Полезно и для red, и для blue (hardening sudoers)."),
 ("AlwaysInstallElevated на Windows — это дыра.","Верно","Если HKLM\\...\\Windows\\CurrentVersion\\Policies\\Installer\\AlwaysInstallElevated = 1, то любой пользователь может установить MSI с SYSTEM привилегиями. Атакующий генерит MSI с payload → SYSTEM. В enterprise это должно быть 0 (и следит GPO)."),
 ("Exfiltration через DNS — это быстро и много.","Неверно","DNS-туннелинг медленный (малые TXT/NULL записи, rate limits), «шумный» для DLP/IDS. Используют для малых данных (credentials, keys) или как fallback. Большие объёмы — HTTPS/обфусцированный туннель, но это уже traffic analysis territory."),
 ("После компрометации логов «ничего не будет».","Опасное утверждение","Локальные логи можно затереть, но: syslog remote, SIEM, EDR, NetFlow, DNS-логи, VSS теневые копии, event tracing в памяти. Advanced blue team имеет несколько источников. «Очистка» — не гарантия, а задержка."),
],
"resources": ["TryHackMe: Junior Penetration Tester, Offensive Pentesting, Uber Toolbox.","HackTheBox: easy → medium machines (после THM).","Книга: «Penetration Testing» (Грегори Сантиаго/Packet) или «The Hacker's Playbook» (список тегов technique).","Своя лаборатория + Metasploitable + Kioptrix. Снэпшоты всегда. Этика: только своё/разрешённое."]
}

LESSON_10 = {
"title": "Урок 10. Реверс-инженерия и анализ malware (базовый уровень)",
"time": "4–6 недель · только свои ВМ-образцы",
"goal": "Понять, как уsembles программы, как читать ассемблер и decompiled код, как анализировать malware в песочнице и под отладчиком. Это мост между « hacker» и «researcher». База для работы с бинарниками.",
"topics": [
 ("10.1 Архитектура процессора и ассемблер","x86/x64 регистры (EAX/RAX, RIP, RSP, флаги), стек/куча, вызовы (call/ret, System V vs Windows calling convention). Чтение простого asm: mov, push/pop, cmp/jcc, jmp. Зачем безопаснику asm: понимать эксплойты, обходить защиты, анализировать malware."),
 ("10.2 Компиляция и бинарники","Исходник → объектный файл → исполняемый. ELF (Linux) vs PE (Windows): заголовки, секции (.text, .data, .bss), reloc, dynamic linking (LD_PRELOAD, import table). Статиес/динамические ссылки, PLT/GOT."),
 ("10.3 Инструменты реверса","GDB/pwndbg (отладка Linux), x64dbg/OllyDbg (Windows), Ghidra (декомпилятор, NSACWA), radare2/rizin, Binary Ninja. IDA Pro (платно, стандарт индустрии). Что смотреть: строки (strings), импорты, main, crypto-константы."),
 ("10.4 Анти-анализ и обход","Packers/обфускаторы (UPX, VMProtect, Themida), анти-отладка (IsDebuggerPresent, timing), анти-виртуализация. Концепт обхода: unpacking, emulation, patching. Не «взломать защиту», а понять, как она работает, чтобы писать更好的 detection."),
 ("10.5 Анализ malware","Песочницы: ANY.RUN, Hybrid-Analysis, Joe Sandbox (бесплатно/условно). Статический анализ: строки, импорты, ресурсы. Динамический: отладка, сетевой трафик (Wireshark), файловые/реестровые изменения. IOC extraction: хэши, C2 домены, mutex, YARA rules."),
 ("10.6 YARA и детект","Правила YARA: строки/байты/логика для поиска malware family. Подпись ≠签名: YARA ловит паттерны, антивирус — signature+heuristic. Написание базового правила, тест на образцах (VirusShare, malshare — осторожно, только в VM)."),
],
"cheatsheet": [
 ("Строки и импорты","strings -a binary.exe | grep -iE 'http|password' · objdump -x binary · dumpbin /imports (Win)"),
 ("GDB basics","gdb ./bin → b main → run → si/ni (step) → x/10i $rip → info registers → bt"),
 ("pwndbg","pwndbg: ctx, vmmap, checksec, pattern create/search, cyclic"),
 ("Ghidra","File → Import → Decompiler (Window → Decompile) → список функций → XREF на main"),
 ("x64dbg","F9 run, F7 step over, F8 step into, F2 breakpoint, search → All references"),
 ("YARA правило","rule Sample { strings: $a = \"malware_string\" condition: $a } · yara -r rules/ samples/"),
 ("Проверка бинаря","checksec binary (RELRO, stack canary, NX, PIE) · file binary · ldd binary"),
 ("Сеть malware","Wireshark + tcpdump в изолированной VLAN · inetsim (fake C2) · Fakenet-ng"),
],
"practice": [
 "Упражнение 10.1. Собери простую C-программу с компилятором, посмотри ассемблер (gcc -S, objdump -d). Найди main, вызовы printf. Пойми, как стек-фрейм выглядит в памяти (gdb, x/20xw $rsp).",
 "Упражнение 10.2. Crackme: скачай простой crackme (crackmes.one, easy), прогони через Ghidra. Найди проверку пароля (strcmp/compare), восстановь пароль из логики. Запиши псевдокод.",
 "Упражнение 10.3. Отладка: в x64dbg/GDB найди, где бинарь проверяет serial, поставь breakpoint на compare, подмени в registers → «зарегайся». Пойми, как работает validation flow.",
 "Упражнение 10.4. Malware-анализ (безопасно!): скачай EICAR тест-файл (не вирус, имитация) и любой безобидный sample из VirusShare (в изолированной ВМ без сети). Прогони strings, импорты, YARA. Опиши: что делает, какие IOC.",
 "Упражнение 10.5. Напиши YARA-правило для детекта простой malware-семьи (по строкам/байтам из своего sample). Протестируй на 5 файлах (свои компиляции + EICAR). Добавь в свой репозиторий.",
 "Упражнение 10.6. Реверс сетевой утилиты: возьми простую программу (например, telnet-клиент или свой echo server), прогони через Ghidra, найди цикл чтения/записи сокета. Нарисуй flow: connect → send/recv → close. Пойми, как выглядит protocol implementation в бинаре.",
],
"quiz": [
 ("Регистр EAX/RAX — это адресная шина.","Неверно","EAX/RAX — регистр процессора (аккумулятор), используется для арифметики/возврата функций. Адресная шина — физическая линия на плате. Регистры — внутри CPU, шина — между чипами."),
 ("Stack canary защищает от переполнения буфера.","Верно","Canary — случайное значение перед адресом возврата в стеке. При smash → canary changed → __stack_chk_fail → abort. Обход: утечка canary, leak через формат-строку, или overwrite самого canary (но он рандомен на процесс). ASLR+canary+NX+PIE = полный набор защит."),
 ("ASLR отключает выполнение данных.","Неверно","ASLR (Address Space Layout Randomization) рандомизирует размещение библиотек/стека/кучи. Отключение выполнения данных — NX/Data Execution Prevention (DEP). Разные защиты, разные биты в header'ах бинаря."),
 ("Ghidra декомпилирует в исходный C.","Частично","Генерирует псевдо-C (декомпилированный вывод), но это не «исходник»: потеряны имена, типы, оптимизации. Читать нужно как ассемблер, свёрнутый в C-подобный вид. Имена функций/переменных часто undefined — восстанавливай по контексту."),
 ("YARA-правило ловит все варианты malware.","Неверно","YARA ловит паттерны (строки/байты/логику). Обход: упаковщик, шифрование payload, полиморфизм, изменение строк. YARA — один из слоёв, не панацея. Поэтому в SOC нужны ещё: EDR, поведенческий анализ, sandbox detonation."),
 ("UPX — это вирус.","Неверно","UPX — легитимный packer (сжимает исполняемый файл). Но malware тоже его использует для обхода AV. Сам UPX не вирус, но «packed UPX file» → повод для подозрения. unpack: upx -d (если не зашифрован)."),
 ("Импорты бинаря показывают, какие API вызывает.","Верно","Import table (PE) / dynamic symbols (ELF) — список функций из DLL/so, которые бинарь использует. malware часто палится по странным импортам (VirtualAllocEx, WriteProcessMemory, CreateRemoteThread → injection). Поэтому импорты — первый триаж."),
 ("Анти-отладка — это всегда DRM.","Неверно","Анти-отладка/анти-виртуализация используется и malware (чтобы усложнить анализ), и легитимным софтом (DRM, защита лицензий). Разница в поведении: malware скрывает C2/payload, DRM — проверяет лицензию. Контекст определяет.")
],
"resources": ["OpenSecurityTraining.info: «Architecture 101: x86-64» и «Reverse Engineering» (бесплатно, отлично).","Ghidra (NSA, бесплатно) + pwndbg + x64dbg — ставь сразу.","Практика: crackmes.one, OverTheWire (binary exploitation), TryHackMe «Introduction to Reverse Engineering».","Осторожно: реальный malware — только в изолированной VLAN без моста в интернет. EICAR — безопасный тест-образец."]
}

LESSON_11 = {
"title": "Урок 11. Защита инфраструктуры: фаерволы, IDS/IPS, SIEM, hardening",
"time": "5–6 недель",
"goal": "Освоить сторону защиты: настройка фаерволов (pfSense, iptables/nftables, Windows Firewall), IDS/IPS (Suricata, Snort), SIEM (Wazuh, ELK, Graylog), hardening (CIS benchmarks, GPO, AppLocker). Понять, как строится defense-in-depth.",
"topics": [
 ("11.1 Defense in Depth","Многоуровневая защита: physical → network → host → application → data. Каждый уровень компенсирует слабости другого. Why «один фаервол» ≠ «безопасно». Модель: detect → prevent → respond → recover."),
 ("11.2 Фаерволы","Stateful vs stateless, правила (allow/deny/log), NAT/PAT, DMZ, VLAN-сегментация. pfSense/OpenSense (GUI, alerts), iptables/nftables (chains, tables), Windows Firewall (GPO). Правила: default deny, least privilege, logging."),
 ("11.3 IDS/IPS","Suricata/Snort: правила (signature, threshold, preprocessors), eve log (JSON), rules language. Пассивный IDS vs активный IPS. Как писать своё правило (alert http any any -> any any (msg:\"...\"; content:\"...\"; sid:1000001; rev:1;)). Ложные срабатывания vs tuning."),
 ("11.4 SIEM и лог-менеджмент","Wazuh (агент + rules + decoders + alerts), ELK (Elasticsearch + Logstash + Kibana), Graylog. Сбор логов: agents (syslog, filebeat, winlogbeat), парсинг (grok, regex), корреляция правила (4625 x5 → alert). Dashboards для SOC."),
 ("11.5 Hardening","CIS Benchmarks (уровни 1–3), Windows: LAPS, Credential Guard, AppLocker/WDAC, restricted admin. Linux: AppArmor/SELinux, auditd, USBGuard, disable unused services. Сетевой hardening: segment, 802.1X, NAC."),
 ("11.6 Управление уязвимостями","Сканеры: Nessus/Greenbone (VM scan), OpenVAS, Qualys. Приоритизация: CVSS, EPSS, exploitation maturity. Пайплайн patch management: тест → пилот → прод → verify. Vulnerability disclosure (coordinated, responsible)."),
 ("11.7 Incident response (базово)","PICERLO: Preparation → Identification → Containment → Eradication → Recovery → Lessons learned. Playbooks: что делать при брутфорсе, ransomware, data leak. Evidence preservation (chain of custody), communication plan."),
],
"cheatsheet": [
 ("iptables basics","iptables -A INPUT -p tcp --dport 22 -j ACCEPT · -L -n -v · -F (flush!) · -P INPUT DROP (default deny)"),
 ("nftables","nft list ruleset · nft add rule inet filter input tcp dport 22 accept"),
 ("Windows Firewall","netsh advfirewall firewall add rule name=\"X\" dir=in action=allow protocol=TCP localport=445 · Get-NetFirewallRule"),
 ("Suricata","suricata -i eth0 -l /var/log/suricata · eve.json · suricata-update · правила в /var/lib/suricata/rules"),
 ("Wazuh","/var/ossec/bin/agent_control -l · /var/ossec/etc/os.conf · rules: <rule id=\"100001\"> · alerts: /var/ossec/logs/alerts/alerts.json"),
 ("ELK","curl -XGET 'localhost:9200/_cat/indices' · kibana dev tools → GET _search · logstash pipeline (grok/dissect)"),
 ("CIS benchmark","CIS-CAT (Windows/Linux), Lynis (linux) · open-scap (SCAP scans)"),
 ("Vulnerability scan","nessuscli/nessusd (Tenable) · greenbone (OSP scanner) · openvas -S scan"),
],
"practice": [
 "Упражнение 11.1. Поставь pfSense в VirtualBox (2 адаптера: WAN/LAN). Настрой default deny LAN, allow SSH только с одного IP, NAT для LAN. Просканируй LAN-сегмент снаружи (nmap из другой ВМ) — что видно?",
 "Упражнение 11.2. Suricata: установи на шлюз-ВМ, включи eve.json. Сгенерируй трафик (curl, nmap scan) → найди alerts в eve.log. Напиши своё правило (alert на конкретный HTTP User-Agent), проверь срабатывание.",
 "Упражнение 11.3. Wazuh: разверни менеджер + агент на Windows-ВМ (из урока 5). Настрой правило: 5 неудачных logon → alert. Сгенерируй брутфорс (hydra на RDP/SMB) → проверь alert в Wazuh dashboard.",
 "Упражнение 11.4. Hardening по CIS: прогони Lynis на своей Ubuntu-ВМ (level 1), исправь top-5 findings. Задокументируй: что изменил, какой риск закрываешь.",
 "Упражнение 11.5. ELK: собери логи (filebeat с Linux, winlogbeat с Windows) в Elasticsearch, построй dashboard: топ-5 source IP, топ-5 event IDs, timeline logons. Это твой мини-SOC.",
 "Упражнение 11.6. Vulnerability scan: Nessus/Greenbone по своей сети. Экспортируй отчёт, prioritизируй по CVSS+EPSS, спланируй patch-окно. Сходи в «релиз» (обновил сервис) → перескан → verify закрыто.",
],
"quiz": [
 ("Фаервол уровня пакета (stateless) достаточно для защиты сервера.","Неверно","Stateless смотрит только на заголовки (IP/порт), не состояние соединения. Stateful (connected) отслеживает сессии → может разрешать return-трафик. Для сервера нужен stateful + application-layer filtering (WAF) + host firewall. Defense in depth, не «один фаервол»."),
 ("IDS и IPS — одно и то же.","Неверно","IDS (入侵 detection) — пассивный, логирует/алертит, не блокирует (или в inline-режиме с задержкой). IPS — активный, может отбросить пакет/разорвать сессию в реальном времени. IDS дешевле в deployment, IPS — сильнее защита, но risk false-positive block."),
 ("SIEM — это просто хранилище логов.","Неверно","SIEM = сбор + нормализация + корреляция + алертинг + дашборды + расследование. Хранилище логов — только один компонент. Ценность SIEM — в правилах корреляции (4625 x5 → alert, new process → baseline deviation) и в том, как аналитик ищет (KQL/SPL)."),
 ("CIS Benchmark level 1 всегда безопаснее level 2.","Неверно","Level 1 (basic) — меньше изменений, совместимость. Level 2 (profiler) — строже, но может сломать приложение. «Безопаснее» зависит от среды: для продакшена часто level 1 + свои компенсирующие контроли. Не «чем строже, лучше» — а «чем уместнее, лучше»."),
 ("AppLocker защищает от запуска любых executables.","Неверно","AppLocker/WDAC контролирует запуск по правилам (publisher, path, hash). Обход: Living-off-the-land бинари (rundll32, regsvr32, mshta), не подписанные, но разрешённые, или запуск из разрешённой папки. AppLocker — слой, не панацея; нужен ещё AMFI/EDR + logging."),
 ("Удаление лога = отсутствие инцидента.","Неверно","Локальный лог можно затереть, но: remote syslog, SIEM, EDR, NetFlow, VSS, memory artifacts. Advanced blue team имеет несколько источников. «Очистка» — не отсутствие инцидента, а задержка детекта. Поэтому incident response включает preservation (chain of custody)."),
 ("NAT скрывает уязвимости.","Неверно","NAT скрывает внутренние IP (network hiding), но не закрывает уязвимости приложения. Если сервис торчит в интернет (port forward), NAT его не защитит. Уязвимости — на уровне приложения/ОС, NAT — сетевой слой. Defense in depth, не «NAT = безопасность»."),
 ("802.1X нужен только в энтерпрайзе.","Неверно","802.1X (port-based network access control) контролирует, кто подключается к порту/точке доступа. В домашней сети может быть (RADIUS + EAP), но редко. В энтерпрайзе — база для NAC (Network Access Control): неаутентифицированное устройство не получает доступ. Концепция переносима.")
],
"resources": ["pfSense docs + TryHackMe «Firewall» модуль.","Suricata rules language (официальный docs, suricata.readthedocs.io).","Wazuh docs + безплтный курс (wazuh.com/training).","CIS Benchmarks (free download) — чек-лист для hardening.","Своя лаборатория: pfSense + Suricata + Wazuh — собери мини-SOC, это портфолио."]
}

LESSON_12 = {
"title": "Урок 12. Облака и контейнеры: безопасность AWS/Azure/GCP, Docker, Kubernetes",
"time": "4–6 недель",
"goal": "Понять, как устроена безопасность в облаках (IAM, сетевые группы, шифрование, audit logs) и контейнерах (Docker isolation, Kubernetes RBAC, network policies). moderno-Infra атакуют через misconfig, не через «взлом ядра».",
"topics": [
 ("12.1 Модели облака и shared responsibility","IaaS/PaaS/SaaS. Что безопасности clouds: cloud provider security OF the cloud, пользователь — security IN the cloud. AWS/Azure/GCP: IAM, VPC, KMS, audit logs (CloudTrail, Activity Log). Почему misconfig — причина №1 утечек (S3 buckets, открытые security groups)."),
 ("12.2 IAM и принципы доступа","Users, roles, policies (JSON), groups, service accounts. Least privilege, condition keys, MFA, access keys rotation. Policy simulation (AWS IAM Policy Simulator, what-if). Почему «admin» в облаке — это тоже риск."),
 ("12.3 Сетевая безопасность облака","VPC/VNet, subnets (public/private), security groups (stateful), NACL (stateless), private endpoints, VPC peering, Transit Gateway. Egress filtering (почему важно), flow logs, VPC endpoints для S3/API (без интернета)."),
 ("12.4 Контейнеры Docker","Изоляция контейнеров: namespaces (PID, NET, MNT), cgroups, capabilities, seccomp, AppArmor. Почему «контейнер ≠ ВМ» (shared kernel). Безопасный Dockerfile: non-root user, read-only fs, minimal base (alpine/distroless), no secrets in image. Runtime: rootless, gVisor/Kata."),
 ("12.5 Kubernetes","Архитектура: control plane (API server, etcd, scheduler), nodes (kubelet, kube-proxy), pods, services, ingress. RBAC (roles, rolebindings), ServiceAccount, NetworkPolicy (egress/ingress), PodSecurityStandards, secrets (etcd encryption). Атаки: escape из pod, lateral movement через service account."),
 ("12.6 DevSecOps","CI/CD безопасность: secret scanning (git-secrets, trufflehog), dependency scanning ( Dependabot, Snyk, OWASP dependency-check), SAST (Semgrep, CodeQL), DAST (OWASP ZAP). Infrastructure as Code security (tfsec, checkov, kICS). Supply chain: SLSA, signing (cosign, notary), SBOM."),
 ("12.7 Observability и мониторинг","Метрики/логи/трейсы: Prometheus + Grafana, ELK, Jaeger. Security monitoring: failed logins, unusual egress, privilege escalation. Alerting (PagerDuty/Opsgenie). Why observability — это и есть detect в SOC."),
],
"cheatsheet": [
 ("AWS CLI basics","aws sts get-caller-identity · aws s3 ls · aws ec2 describe-instances · aws iam list-users"),
 ("Проверить S3 bucket","aws s3api get-public-access-block · s3://bucket публичный? → curl http://bucket.s3.amazonaws.com/key"),
 ("IAM policy simulate","aws iam simulate-principal-policy · Policy Simulator (console) · access-analyzer (AWS)"),
 ("Docker security","docker scout cves image · trivy image <img> · docker run --user 1000:1000 --read-only --cap-drop ALL · rootless docker"),
 ("K8s RBAC","kubectl auth can-i --as system:serviceaccount:ns:sa get pods · kubectl get rolebindings -A"),
 ("NetworkPolicy","kubectl apply -f netpol.yaml (egress: deny-all, then allow specific) · calico/cilium policies"),
 ("Secrets scanning","trufflehog filesystem . · gitleaks detect · git-secrets · pre-commit hook"),
 ("Terraform scan","tfsec . · checkov -d . · kICS (k8s IaC scan)"),
],
"practice": [
 "Упражнение 12.1. AWS free tier (или Azure): создай S3 bucket, закрой публичный доступ, настрой VPC + private subnet для EC2. Просканируй себя (nmap извне) — что видно? Задокументируй, как misconfig выглядит.",
 "Упражнение 12.2. IAM: создай пользователя с policy только на один S3 bucket (least privilege). Попробуй получить доступ к другому → denied. Настрой MFA для root и IAM user. Policy simulate — проверь, что разрешено/запрещено.",
 "Упражнение 12.3. Docker hardening: возьми уязвимый образ (vulnerable by design, например, archive of broken image), просканируй trivy, найди CVE. Перепиши Dockerfile: non-root, read-only, minimal base. Пересканируй → меньше findings.",
 "Упражнение 12.4. Kubernetes (minikube/kind): разверни pod с default SA, проверь kubectl auth can-i (может ли читать secrets?). Настрой NetworkPolicy: deny-all egress, allow только DNS. Попробуй из pod выйти в интернет → заблокировано.",
 "Упражнение 12.5. Secret scanning: установи trufflehog/gitleaks на свой репозиторий (из уроков 3–9). Найди «случайные» секреты в истории git. Настрой pre-commit hook, чтобы блокировать коммит с секретом.",
 "Упражнение 12.6. Мини-SOC в облаке: CloudTrail + GuardDuty (AWS) или Activity Log + Sentinel (Azure). Сгенерируй событие (создал S3 bucket публично) → найди в логах → настроил alert. Это облачный детект.",
],
"quiz": [
 ("В облаке безопасность обеспечивает провайдер.","Неверно","Shared responsibility model: провайдер — security OF the cloud (физическая инфраструктура, hypervisor), пользователь — security IN the cloud (IAM, сети, данные, приложения). Утечка S3 из-за публичного bucket — это косяк пользователя, не AWS."),
 ("Security group stateful, NACL stateless.","Верно","SG отслеживает состояние соединения (return-трафик разрешён автоматически). NACL — stateless (нужны правила и on inbound, и on outbound). Это частый вопрос на собеседовании и причина «странных» сетевых проблем в AWS."),
 ("Контейнер даёт такую же изоляцию, как ВМ.","Неверно","Контейнеры разделяют ядро хоста (namespaces + cgroups — изоляция, но не аппаратная). Escape из контейнера (privileged, mount docker.sock, cap_sys_admin) → доступ к хосту. ВМ — полноценная изоляция через hypervisor. Поэтому sensitive workloads → ВМ/gVisor/Kata."),
 ("Kubernetes ServiceAccount по умолчанию может читать secrets.","Зависит от RBAC","По умолчанию в namespace есть default SA с ограниченными правами, но если RBAC не настроен (или cluster-admin для всех), то да. Поэтому: настрой RBAC (least privilege), PodSecurityStandards, network policies. Default ≠ secure по умолчанию в старых кластерах."),
 ("SAST находит все уязвимости в коде.","Неверно","SAST (статический анализ) находит паттерны (SQLi, XSS, hardcoded secrets), но пропускает логику (IDOR, business logic flaws, race conditions). Нужен DAST (динамический, OWASP ZAP) + ручной пентест + code review. Инструменты — слой, не панацея."),
 ("Secrets можно хранить в переменных окружения git-репозитория.","Опасное утверждение","Переменные окружения в .env, закоммиченные в git → утечка (история git помнит навсегда!). Секреты — только в vault/KMS/secret manager, .env в .gitignore, rotation. «Временная переменная» в git = постоянная утечка."),
 ("Supply chain атаки (SolarWinds, log4j) невозможны, если твои зависимости из официальных репозиториев.","Неверно","SolarWinds — компрометация build-процесса/дистрибутива. log4j — уязвимость в библиотеке. Официальный репозиторий ≠ безопасный: dependency confusion, typosquatting, скомпрометированный maintainer. Поэтому: SBOM, signing (cosign), dependency pinning, private registry mirror."),
 ("Observability (метрики+логи+трейсы) — это только для SRE.","Неверно","Observability — основа detect в SOC: аномалии в метриках, корреляция логов, трейсы атаки через сервисы. Security monitoring использует те же данные, что и SRE, но другие правила/алерты. Один пайплайн, два потребителя (SRE + SecOps).")
],
"resources": ["AWS/Azure/GCP security docs (well-architected security framework).","Kubernetes security docs (kubernetes.io/docs/concepts/security).","TryHackMe: «Junior Security Engineer», «SOC Level 1» (бесплатно).","Практика: свой free-tier аккаунт + minikube. Облачные misconfig — это то, за что реально платят баунти, учись видеть."]
}

MODULE_2 = {
"name": "МОДУЛЬ 2. ИНФРАСТРУКТУРА И ЗАЩИТА (месяцы 5–9)",
"subtitle": "Наступательные и защитные навыки: веб-уязвимости, пентест-методология, реверс, защита инфраструктуры, облака и контейнеры. Здесь ты перестаёшь быть «новичком» и становишься junior-инженером.",
"lessons": [LESSON_7, LESSON_8, LESSON_9, LESSON_10, LESSON_11, LESSON_12]
}