Role: opennebula.deploy.opennebula.leader
=========================================

A role that detects the Leader.

Requirements
------------

N/A

Role Variables
--------------

| Name              | Type   | Default    | Example       | Description                                               |
|-------------------|--------|------------|---------------|-----------------------------------------------------------|
| `frontend_group`  | `str`  | `frontend` |               | Custom name of the Frontend group in the inventory.       |
| `one_vip`         | `str`  | undefined  | `10.11.12.13` | When OpenNebula is in HA mode it points to the Leader.    |
| `one_leader_ansible_host` | `str` | undefined | `198.51.100.11` | Optional SSH address or hostname used to query the zone during Leader discovery. |
| `ping_port`       | `int`  | `22`       |               | TCP port to check while detecting the Leader.             |
| `force_ha`        | `bool` | `false`    |               | Deploy OpenNebula in HA mode even with a single Frontend. |

### Separate service and management networks

When `one_vip` belongs to a service network, it may expose OpenNebula services
without allowing SSH access from the Ansible controller. Frontends can instead
be reached through their management addresses. Set `one_leader_ansible_host`
to the management address or hostname of a frontend that can run `onezone show`:

```yaml
all:
  vars:
    one_vip: 192.0.2.100
    one_vip_cidr: 24
    one_vip_if: eth1
    one_leader_ansible_host: 198.51.100.11

frontend:
  hosts:
    frontend1: { ansible_host: 198.51.100.11 }
    frontend2: { ansible_host: 198.51.100.12 }
```

The override takes precedence over the detected Leader's `ansible_host`.
Without an override, the role uses the selected Leader's inventory connection
address, falling back to its inventory name when `ansible_host` is unset.
If the current candidate, such as a service VIP, is absent from the inventory,
the role uses the first frontend's connection address or inventory name.

The SSH target must be reachable using the configured SSH user and connection
arguments. It is used to query the zone and discover the actual Leader;
the addressed frontend does not have to be the Leader. This setting does not
change the service VIP or select which frontend becomes Leader.

Dependencies
------------

N/A

Example Playbook
----------------

```yaml
- hosts: frontend:node
  tasks:
    - ansible.builtin.include_role:
        name: opennebula.deploy.opennebula.leader
      when: leader is undefined
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
