Role: opennebula.deploy.repository
==================================

A role that creates various package repository configs on Debian/RedHat-like distros.

Requirements
------------

N/A

Role Variables
--------------

| Name                            | Type   | Default       | Example             | Description                                                           |
|---------------------------------|--------|---------------|---------------------|-----------------------------------------------------------------------|
| `one_version`                   | `str`  | `6.8`         | `6.8.3`             | OpenNebula version (CE/EE is decided by the presence of `one_token`). |
| `one_token`                     | `str`  | undefined     | `asd123as:123asd12` | OpenNebula Enterprise Edition subscription token.                     |
| `repos_enabled`                 | `list` | undefined     | `[frr]`             | Explicitly enable a subset of repositories or `[]` to disable all.    |
| `repos_enabled_defaults`        | `list` | (check below) | `[frr]`             | Default repositories requested by the current play/role.              |
|                                 |        |               |                     |                                                                       |
| `ceph_repo_force_trusted`       | `bool` | `false`       |                     | Disable Ceph GPG / SSL repo verification.                             |
| `ceph_repo_key_path`            | `dict` |               |                     | Ceph GPG key paths for Debian/RedHat distros.                         |
| `ceph_repo_key_url`             | `dict` |               |                     | Ceph GPG key urls for Debian/RedHat distros.                          |
| `ceph_repo_path`                | `dict` |               |                     | Ceph repo definition paths for Debian/RedHat distros.                 |
| `ceph_repo_url`                 | `dict` |               |                     | Ceph repo url for Debian/RedHat distros.                              |
|                                 |        |               |                     |                                                                       |
| `frr_repo_force_trusted`        | `bool` | `false`       |                     | Disable FRR GPG / SSL repo verification.                              |
| `frr_repo_key_path`             | `dict` |               |                     | FRR GPG key paths for Debian/RedHat distros.                          |
| `frr_repo_key_url`              | `dict` |               |                     | FRR GPG key urls for Debian/RedHat distros.                           |
| `frr_repo_path`                 | `dict` |               |                     | FRR repo definition paths for Debian/RedHat distros.                  |
| `frr_repo_url`                  | `dict` |               |                     | FRR repo url for Debian/RedHat distros.                               |
|                                 |        |               |                     |                                                                       |
| `grafana_repo_force_trusted`    | `bool` | `false`       |                     | Disable Grafana GPG / SSL repo verification.                          |
| `grafana_repo_key_path`         | `dict` |               |                     | Grafana GPG key paths for Debian/RedHat distros.                      |
| `grafana_repo_key_url`          | `dict` |               |                     | Grafana GPG key urls for Debian/RedHat distros.                       |
| `grafana_repo_path`             | `dict` |               |                     | Grafana repo definition paths for Debian/RedHat distros.              |
| `grafana_repo_url`              | `dict` |               |                     | Grafana repo url for Debian/RedHat distros.                           |
|                                 |        |               |                     |                                                                       |
| `opennebula_repo_force_trusted` | `bool` | `false`       |                     | Disable OpenNebula GPG / SSL repo verification.                       |
| `opennebula_repo_key_path`      | `dict` |               |                     | OpenNebula GPG key paths for Debian/RedHat distros.                   |
| `opennebula_repo_key_url`       | `dict` |               |                     | OpenNebula GPG key urls for Debian/RedHat distros.                    |
| `opennebula_repo_path`          | `dict` |               |                     | OpenNebula repo definition paths for Debian/RedHat distros.           |
| `opennebula_repo_url`           | `dict` |               | (check below)       | OpenNebula repo url for Debian/RedHat distros.                        |
| `opennebula_repo_pre_enable`    | `dict` |               |                     | Deprecated. Use `repo_pre_enable`.                                    |
|                                 |        |               |                     |                                                                       |
| `repo_pre_enable`               | `dict` | `{}`          | (check below)       | Extra repository and prerequisite package overrides.                  |

Dependencies
------------

N/A

Notes
-----

In SLES 15 the Desktop Applications, Public Cloud and Web and Scripting modules and the SUSE
Package Hub extension are registered by default (`sle-module-desktop-applications`,
`sle-module-public-cloud`, `sle-module-web-scripting`, `PackageHub`, all for `15.<SP>/<arch>`).
The Web and Scripting Module provides `nodejs24` required by FireEdge (SLES 15 SP7 with
maintenance updates applied).

In Rocky Linux (9 and 10) the AlmaLinux OpenNebula repository is used (there is no dedicated Rocky Linux
repository) and the `epel-release` package is installed from the distro's `extras` repository.

In SLES 16 only the SUSE Package Hub extension is registered by default (`PackageHub/16.0/<arch>`).
The optional `python313-pyone` bindings additionally require `python313-grpcio`, which is only
available in the SUSE HA Extension (`sle-ha/16.0/<arch>`, extra registration code). If you need
them, register the extension manually before running one-deploy:

    SUSEConnect -p sle-ha/16.0/x86_64 -r <regcode>

Example Playbook
----------------

```yaml
- hosts: frontend:node
  vars:
    repos_enabled_defaults: [ceph, frr, grafana, opennebula] # role defaults
    repos_enabled: [frr, opennebula] # optional subset; [] disables all repos

    # Enable OpenNebula EE repo.
    one_token: 'asd123as:123asd12'

    # Set the DNF repositories to enable on AlmaLinux 9.
    repo_pre_enable:
      AlmaLinux:
        config_manager:
          '9': [epel, crb]

    # Use custom / local / insecure OpenNebula repo.
    opennebula_repo_force_trusted: true
    opennebula_repo_url:
      RedHat: http://10.11.12.13/repo/6.8/AlmaLinux/
      Ubuntu: http://10.11.12.13/repo/6.8/Ubuntu/22.04/
  roles:
    - role: opennebula.deploy.helper.facts
    - role: opennebula.deploy.repository
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
