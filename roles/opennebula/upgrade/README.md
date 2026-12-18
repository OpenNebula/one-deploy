Role: opennebula.deploy.opennebula.upgrade
==========================================

A role that upgrades OpenNebula.

Requirements
------------

N/A

Role Variables
--------------

N/A

Dependencies
------------

- `opennebula.deploy.database`
- `opennebula.deploy.repository`
- `opennebula.deploy.opennebula.server`
- `opennebula.deploy.opennebula.leader`

Example Playbook
----------------

```yaml
- hosts: frontend:node
  vars:
    one_version: '7.4.1'
  roles:
    - role: opennebula.deploy.helper.facts
    - role: opennebula.deploy.opennebula.upgrade
```

Interrupted upgrades
--------------------

The role stores a separate `checkpoint.json` on each FE and HV under `opennebula_upgrade_dir` (default `/var/one-deploy/upgrade`).
Keep these files and the failed play recap. Check every zone member before deciding how to resume.

| Checkpoints across the zone                                              | Recovery                                                                                                                 |
|--------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| None, failure before shutdown                                            | Fix the error and rerun. Repository setup runs before the first checkpoint.                                              |
| Any `prepared`                                                           | Follow the manual recovery steps below. Package or database changes may have started.                                    |
| All `applied`                                                            | Fix the startup error and rerun to restart services, sync HVs and restore scheduling.                                    |
| Both `applied` and `completed`, with no missing files                    | Rerun to finish checkpoint cleanup. Startup already finished across the batch.                                           |
| Only `completed` files remain                                            | Rerun to remove the remaining checkpoints.                                                                               |
| Invalid or conflicting checkpoints, or missing files alongside `applied` | Verify the original inventory, target and saved Leader. Recover missing or damaged files from the same run if available. |

Rerun the same playbook with the original `one_version` and the full zone in one batch.
If the role rejects the checkpoints, keep them for manual recovery.

### Manual recovery

1. Save a copy of each checkpoint with its host name. Use the failed task and
   logs to determine how far each host progressed. The FE's `backup` field
   records a directory allocated before shutdown. Verify its contents before
   using it. It may be empty or incomplete and does not contain the database.

2. If package replacement never started, verify the original packages and
   configuration. Restore the FE services and HV states described below.

3. If replacement started or its status is uncertain, check package versions,
   `onecfg` and `onedb` results, and the results of any database synchronization tasks.
   Complete the upgrade manually or restore a consistent pre-upgrade set of
   packages, configuration and databases. A version file alone cannot prove
   that migration succeeded.

4. Restore the services listed in each FE's `units.frontend`. Verify leadership
   and HA health before restoring scheduling. Match each HV against `hv.id`
   and its original `hv.state`. Leave previously disabled or offline HVs
   (states `4`, `7`, `8`) untouched.

5. Only after verifying the whole zone, move any remaining `checkpoint.json`
   files out of the upgrade directory on all hosts. Retry a fresh upgrade only
   if the original installation was restored. Deleting checkpoints earlier
   can cause a retry to treat temporarily disabled HVs as originally disabled.

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
