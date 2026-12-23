# -*- coding: utf-8 -*-
"""Глава 12. Облака и контейнеры."""

META = dict(
    num=12,
    accent="purple",
    diagrams=[
        ("ch12_cloud.png", "Модели облака: IaaS/PaaS/SaaS и shared responsibility"),
        ("ch12_docker.png", "Docker: образ, контейнер, хост, namespaces/cgroups"),
        ("ch12_k8s.png", "Kubernetes: control plane и ноды"),
        ("ch12_iam.png", "IAM: политики, роли, наименьшие привилегии"),
    ],
    lead="Облако и контейнеры изменили периметр: граница сети больше не равна границе безопасности. Идентичность (IAM) стала новым периметром, а контейнер — process-ом на общем ядре. Эта глава даёт карту AWS/Azure/GCP и Docker/Kubernetes.",
    sections=[
        ("Модели облака и разделение ответственности", [
            ("p", "IaaS (virtual machines), PaaS (managed services), SaaS (готовое приложение). Shared responsibility модель: провайдер отвечает ЗА облако, ты — В облаке. Самая частая ошибка новичка — думать, что «облако безопасное по умолчанию»."),
        ]),
        ("IAM — новый периметр", [
            ("p", "Политики IAM описывают: кто (principal), что (action), над чем (resource). Принцип наименьших привилегий: начинай с deny-all, добавляй точечно. Ротация ключей, временные креды (STS), управление секретами (Vault, Secrets Manager). Утёкший access key = компрометация счёта: мониторь аномалии (CloudTrail, Activity logs)."),
            ("callout", "warn", "80% облачных инцидентов — публичные хранилища и переусердствовавшие политики. Проверяй bucket policies и role trust relationships так же часто, как пароли."),
        ]),
        ("Docker", [
            ("p", "Контейнер делит ядро хоста: namespaces изолируют вид, cgroups лимитят ресурсы, seccomp/AppArmor фильтруют syscalls. Опасности: run как root, mount docker.sock (== root на хосте), privileged-контейнеры, образы с уязвимостями из старых базовых образов. Сканируй образы (Trivy), пинь версии, ставь read-only rootfs."),
            ("code", "docker run --rm -it --read-only --cap-drop ALL alpine sh\ntrivy image nginx:latest"),
        ]),
        ("Kubernetes", [
            ("p", "Control plane (API server, scheduler, etcd) и ноды (kubelet, container runtime). Безопасность: RBAC, сетевые политики (default deny), Pod Security Standards, секреты (не в env, а в Secret + шифрование at rest), audit logging. Multi-tenancy требует изоляции namespaces и квот."),
        ]),
    ],
)
