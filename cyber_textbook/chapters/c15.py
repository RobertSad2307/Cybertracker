# -*- coding: utf-8 -*-
"""Глава 15. Secure coding, DevSecOps и AppSec."""

META = dict(
    num=15,
    accent="green",
    diagrams=[
        ("ch15_sdlc.png", "Secure SDLC: shift-left"),
        ("ch15_pipeline.png", "DevSecOps: проверки безопасности в CI/CD"),
        ("ch15_scanners.png", "SAST / DAST / SCA / IAST: что чем ловит"),
        ("ch15_stride.png", "STRIDE: 6 классов угроз"),
        ("ch15_secrules.png", "Правила безопасного кода"),
    ],
    lead="Баг, найденный в продакшене, в ~100 раз дороже, чем найденный на этапе кода. DevSecOps сдвигает безопасность влево — к требованиям, дизайну и commit-у. Эта глава учит встраивать защиту в процесс разработки, а не пришивать её снаружи.",
    sections=[
        ("Shift-left и Secure SDLC", [
            ("p", "Каждая фаза SDLC получает security-активность: требования (threat modeling, STRIDE), дизайн (безопасная архитектура), код (SAST, линтеры, review), build (SCA зависимостей, подпись), тест (DAST, фаззинг), деплой (проверка IaC, admission policies), run (мониторинг,响应). Чем раньше найдено — тем дешевле исправить."),
        ]),
        ("Классы сканеров", [
            ("p", "SAST анализирует исходный код (белый ящик): Semgrep, CodeQL. DAST бьёт по рантайму (чёрный ящик): OWASP ZAP, Nuclei. SCA аудитит зависимости на CVE: Dependabot, Snyk. IAST ставит инструмент внутрь приложения во время тестов. Один класс не заменяет другие: SAST не видит конфиги, DAST не видит мёртвый код, SCA не видит твою логику."),
        ]),
        ("CI/CD pipeline", [
            ("p", "Проверки встраиваются в пайплайн: pre-commit хуки (secrets-detection), SAST/SCA на build, security-тесты на test, скан образов (Trivy) и подпись на package, admission policies на деплой, runtime-детект в проде. Блокирующие проверки должны быть быстрыми (10 минут), тяжёлые — ночные сканы."),
            ("code", "# .github/workflows/security.yml (фрагмент)\n- name: SAST (semgrep)\n  run: semgrep --config auto --error .\n- name: SCA (trivy)\n  run: trivy fs --exit-code 1 ."),
        ]),
        ("Threat modeling: STRIDE", [
            ("p", "STRIDE классифицирует угрозы: Spoofing (подмена личности), Tampering (подмена данных), Repudiation (отказ от действий), Information disclosure (утечка), Denial of service (отказ), Elevation of privilege (эскалация). На каждую пару — контрмера: аутентификация, целостность, аудит-логи, шифрование, rate limits, минимальные привилегии."),
        ]),
        ("Правила безопасного кода", [
            ("p", "Валидация ввода (белые списки), проверка прав на каждом запросе, секреты только в vault/env/KMS, обновление и пининг зависимостей, security-логирование без секретов и PII, fail-safe (ошибка = отказ, а не «открыли доступ»). OWASP ASVS — готовый чек-лист, сверяйся при каждом PR."),
            ("callout", "remember", "Безопасность — это не слой поверх кода, а свойства кода: валидный ввод, минимальные привилегии, наблюдаемость. Слой можно сжечь, свойства — нельзя."),
        ]),
    ],
)
