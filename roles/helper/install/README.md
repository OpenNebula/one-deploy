Role: opennebula.deploy.helper.install
======================================

A role that pre-installs OS packages.

Requirements
------------

N/A

Role Variables
--------------

| Name                          | Type   | Default               | Description                                                    |
|-------------------------------|--------|-----------------------|----------------------------------------------------------------|
| `install_extra_frontend_pkgs` | `dict` | (check role defaults) | Ensure extra packages are always present (per each OS family). |
| `install_extra_node_pkgs`     | `dict` | (check role defaults) | Ensure extra packages are always present (per each OS family). |

Dependencies
------------

N/A

Example Playbook
----------------

```yaml
- hosts: frontend:node
  vars:
    install_extra_frontend_pkgs:
      Debian: [socat]
  roles:
    - role: opennebula.deploy.helper.facts
    - role: opennebula.deploy.repository
    - role: opennebula.deploy.helper.install
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
