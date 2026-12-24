<div align="center">

# Homelab ESADO

**Infrastructure auto-hébergée pour le réseau domestique, le streaming familial et les applications web.**

<p>
  <a href="https://www.proxmox.com/"><img src="docs/icons/proxmox.svg" width="32" height="32" alt="Proxmox VE" title="Proxmox VE"></a>
  <a href="https://developer.hashicorp.com/terraform"><img src="docs/icons/terraform.svg" width="32" height="32" alt="Terraform" title="Terraform"></a>
  <a href="https://www.ansible.com/"><img src="docs/icons/ansible.svg" width="32" height="32" alt="Ansible" title="Ansible"></a>
  <a href="https://www.docker.com/"><img src="docs/icons/docker.png" width="32" height="32" alt="Docker" title="Docker"></a>
  <a href="https://caddyserver.com/"><img src="docs/icons/caddy.png" width="32" height="32" alt="Caddy" title="Caddy"></a>
  <a href="https://www.keycloak.org/"><img src="docs/icons/keycloak.svg" width="32" height="32" alt="Keycloak" title="Keycloak"></a>
  <a href="https://adguard.com/adguard-home/overview.html"><img src="docs/icons/adguard-home.svg" width="32" height="32" alt="AdGuard Home" title="AdGuard Home"></a>
  <a href="https://jellyfin.org/"><img src="docs/icons/jellyfin.svg" width="32" height="32" alt="Jellyfin" title="Jellyfin"></a>
  <a href="https://prometheus.io/"><img src="docs/icons/prometheus.svg" width="32" height="32" alt="Prometheus" title="Prometheus"></a>
  <a href="https://grafana.com/oss/grafana/"><img src="docs/icons/grafana.svg" width="32" height="32" alt="Grafana" title="Grafana"></a>
</p>

[Architecture](#architecture-actuelle) · [Réalisations](#réalisations) · [Exemples](#explorer-le-dépôt)

![Illustration du projet Homelab ESADO avec un serveur compact et un commutateur réseau.](docs/homelab-cover.webp)

</div>

J’ai construit ce homelab autour de Jellyfin, puis fait évoluer l’infrastructure pour déployer, surveiller et sauvegarder plusieurs services. Root Camp et la supervision disposent aujourd’hui de leurs propres machines virtuelles. Le serveur historique assure encore l’accès web, l’authentification, les services réseau et le streaming.

## Architecture actuelle

<picture>
  <source media="(max-width: 700px)" srcset="docs/architecture-portfolio-mobile.svg">
  <img src="docs/architecture-portfolio.svg" alt="Architecture de Homelab ESADO. Caddy donne accès aux services web. AdGuard Home gère le réseau local. Terraform, Ansible et Proxmox assurent l’exploitation et les sauvegardes.">
</picture>

| Rôle | Services et choix d’architecture |
|---|---|
| Accès web | Caddy termine le TLS. Keycloak fournit l’authentification unique, avec oauth2-proxy et des droits par rôle pour les services protégés. |
| Réseau et média | AdGuard Home gère le DNS et le DHCP domestiques. Jellyfin utilise une Quadro P1000 passée à la VM pour le transcodage matériel. |
| Applications | Root Camp fonctionne dans une VM Debian dédiée. Sa base bénéficie d’une sauvegarde quotidienne. |
| Supervision | Prometheus collecte les métriques des services et des sondes HTTP. Grafana les présente et envoie les alertes sur Telegram. |
| Administration | Terraform provisionne les VM et le modèle Debian. Ansible configure les machines depuis une VM de gestion. |

## Réalisations

- **Séparer les applications du serveur média.** J’ai migré Root Camp et la supervision vers des VM dédiées et vérifié les services après bascule. [Historique de l’architecture](docs/evolution.md)
- **Unifier la connexion aux services web.** J’ai mis en place le SSO avec Keycloak et un workflow de validation des inscriptions, tout en conservant la connexion depuis les applications Jellyfin. [Passerelle SSO](auth/sso-gateway/)
- **Accélérer le streaming sur un GPU de portable.** J’ai documenté le passthrough PCI, les étapes de diagnostic et la configuration qui a permis d’utiliser NVENC. [Retour d’expérience GPU](docs/transcodage-gpu.md)
- **Maîtriser la rotation des sauvegardes.** J’ai vérifié la liste des archives à retirer avant d’appliquer la nouvelle rétention Proxmox, ce qui a libéré **63 Go**. J’ai aussi vérifié le démarrage d’une VM restaurée sur un réseau isolé. [Exemples de sauvegarde](backup/)

## Explorer le dépôt

| Sujet | Documentation et exemples |
|---|---|
| Routage HTTPS | [Caddy et proxy inverse](proxy/) |
| Identité et accès | [Keycloak, oauth2-proxy et validation des inscriptions](auth/) |
| Métriques et alertes | [Prometheus, Grafana et bot Telegram](monitoring/) |
| Services média | [Exemples Docker Compose](media/) et [schéma média d’origine](docs/architecture.svg) |

## Prochaines étapes

Créer une copie de sauvegarde hors du serveur, valider une restauration applicative de bout en bout et ajouter une sonde indépendante du homelab.

[Retour au portfolio](https://esado95.github.io/) · [Sources des logos](docs/technology-icons.md)
