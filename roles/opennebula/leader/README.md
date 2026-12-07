Role: opennebula.deploy.opennebula.leader
=========================================

A role that sets `leader` to the inventory hostname of the elected OpenNebula leader.
In HA mode, it queries the frontends in inventory order with `onezone show --json`
and stops after the first response that identifies exactly one leader in the zone's
frontend group. A single frontend in standalone mode is selected directly.

Requirements
------------

HA discovery requires access to the frontend CLI and its local oneadmin credentials.

Role Variables
--------------

| Name                   | Type   | Default | Description                                               |
|------------------------|--------|---------|-----------------------------------------------------------|
| `force_ha`             | `bool` | `false` | Deploy OpenNebula in HA mode even with a single Frontend. |
| `leader_attempt_count` | `int`  | `6`     | Total number of frontend probes.                          |

For VIP configuration, including `one_vip` and `one_vips`, see the
[opennebula.server role](../server/README.md). Leader discovery queries frontend
inventory hosts directly and does not depend on these VIP settings.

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
