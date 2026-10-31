Role: opennebula.deploy.lxc
===========================

A role that manages OpenNebula LXC Nodes/Hosts.

Requirements
------------

N/A

Role Variables
--------------

| Name               | Type   | Default        | Example       | Description                                            |
|--------------------|--------|----------------|---------------|--------------------------------------------------------|
| `leader`           | `str`  | undefined      | `10.11.12.13` | When OpenNebula is in HA mode it points to the Leader. |
| `node_hv`          | `str`  | undefined      | `lxc`         | Select `lxc` hypervisor.                               |
| `one_hostname`     | `str`  | `ansible_host` | `lxc01`       | (host var) Name the Node is registered under.          |
| `onehost.template` | `dict` | `{}`           |               | Host template attributes to add or update.             |
| `lxc_ok_to_reboot` | `bool` | `true`         |               | Give consent to reboot the HV node if necessary.       |

Dependencies
------------

- opennebula.deploy.opennebula.leader
- ansible.posix

Example Playbook
----------------

```yaml
- hosts: node
  roles:
    - role: opennebula.deploy.helper.facts
    - { role: opennebula.deploy.lxc, node_hv: lxc }
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
