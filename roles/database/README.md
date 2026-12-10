Role: opennebula.deploy.database
================================

A role that performs initial configuration of the OpenNebula database.

Requirements
------------

N/A

Role Variables
--------------

| Name          | Type  | Default      | Example | Description                                           |
|---------------|-------|--------------|---------|-------------------------------------------------------|
| `db_backend`  | `str` | `MariaDB`    |         | `MariaDB` or `SQLite`.                                |
| `db_name`     | `str` | `opennebula` |         | Name of the database/schema used by OpenNebula.       |
| `db_owner`    | `str` | `oneadmin`   |         | User used by OpenNebula to access the database.       |
| `db_password` | `str` | `opennebula` |         | Password used by OpenNebula to authenticate the user. |
| `db_auth`     | `str` | `password`  | `unix_socket` | Authentication mode for a local MariaDB. |
| `db_socket_remove_wildcard` | `bool` | `false` | | Allow removal of the legacy `oneadmin@'%'` account when migrating to socket authentication. |

MariaDB socket authentication
-----------------------------

Set `db_auth: unix_socket` in inventory for the frontends using local MariaDB.
This mode requires `db_owner: oneadmin`, the MariaDB `unix_socket` plugin,
and administrative access through the local socket as root. The OpenNebula
daemon and the role's database maintenance commands connect as the Linux user
`oneadmin`. Use the same database authentication settings for frontends and
federation peers participating in database synchronization.

The role grants `oneadmin@localhost` privileges on `db_name` only, without
grant option. Schema-wide privileges cover database initialization, restore
and upgrades. When migrating the account created by earlier versions, the role
revokes its legacy global grants before granting schema access.

For an existing deployment, schedule the change during a maintenance window
and run the full frontend playbook so it also updates `oned.conf` and restarts
OpenNebula. If `oneadmin@'%'` exists, confirm that no other clients use it,
then set `db_socket_remove_wildcard: true` for the migration. The role verifies
that the local socket login works before dropping that account.

Dependencies
------------

N/A

Example Playbook
----------------

```yaml
- hosts: frontend
  roles:
    - role: opennebula.deploy.helper.facts
    - role: opennebula.deploy.database
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
