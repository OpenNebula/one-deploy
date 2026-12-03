Role: opennebula.deploy.gui
===========================

A role that manages Sunstone and FireEdge services.

Requirements
------------

N/A

Role Variables
--------------

| Name                           | Type   | Default                                                | Example             | Description                                                                      |
|--------------------------------|--------|--------------------------------------------------------|---------------------|----------------------------------------------------------------------------------|
| `private_fireedge_endpoint`    | `str`  | `http://localhost:2616`                                |                     | FireEdge URL used internally in Sunstone / reverse proxies.                      |
| `one_token`                    | `str`  | undefined                                              | `asd123as:123asd12` | OpenNebula Enterprise Edition subscription token.                                |
| `one_fqdn`                     | `str`  | undefined                                              | `nebula.example.io` | Fully qualified domain name of the OpenNebula instance.                          |
| `one_vip`                      | `str`  | undefined                                              | `10.11.12.13`       | When OpenNebula is in HA mode it points to the Leader.                           |
| `ssl.web_server`               | `enum` | `apache`                                               | (check below)       | Enable reverse proxy with SSL termination with Apache2 or nginx over HTTPS/443.  |
| `ssl.key`                      | `str`  | `/etc/ssl/private/opennebula-key.pem`                  |                     | Private key path on the target Front-end (the file must be readable).            |
| `ssl.certchain`                | `str`  | `/etc/ssl/certs/opennebula-certchain.pem`              |                     | Certificate chain path on the target Front-end (the file must be readable).      |
| `ssl.generate_cert`            | `bool` | `false`                                                | `true`              | Generate a CA and a certificate signed by that CA for the reverse proxy.         |
| `sunstone_views_base_dir`      | `str`  | `/etc/one/fireedge/sunstone/views/`                    |                     | Default destination for view definitions on OpenNebula Front-ends.               |
| `sunstone_views_config_file`   | `str`  | `/etc/one/fireedge/sunstone/views/sunstone-views.yaml` |                     | Default sunstone-views.yaml file path on OpenNebula Front-ends.                  |
| `sunstone_views[].name`        | `str`  | undefined                                              | `customview`        | A name of the view (a key inside sunstone_views.yml).                            |
| `sunstone_views[].label`       | `str`  | undefined                                              | `Custom View`       | A label of the view (visible in Sunstone UI).                                    |
| `sunstone_views[].description` | `str`  | undefined                                              | `A custom view`     | A description of the view.                                                       |
| `sunstone_views[].groups`      | `list` | undefined                                              | `[users]`           | Members of these groups can use the view in Sunstone UI.                         |
| `sunstone_views[].source_dir`  | `str`  | undefined                                              | `customview`        | A directory relative to "{{ inventory_dir }}/views/" containing view definition. |

NGINX TLS profile and snippets
------------------------------

These variables accept NGINX directives as strings and default to empty.

| Variable | NGINX context | Purpose |
|----------|---------------|---------|
| `gui_nginx_tls_profile` | `http` | Shared TLS protocols, cipher suites and curves. HTTPS virtual hosts on the same NGINX instance inherit the profile unless they override the settings. |
| `gui_nginx_http_snippet` | `http` | Shared definitions such as rate-limit zones and access log formats. |
| `gui_nginx_vhost_snippet` | GUI HTTPS `server` | Apply request limits, body size and access logging to the GUI. When set, it replaces the role's unlimited body size and disabled FireEdge access log defaults. |

The role installs the TLS profile and HTTP snippet in `/etc/nginx/conf.d/`
before rendering the GUI virtual host and before starting or reloading NGINX.
An API virtual host on the same instance can inherit the TLS profile and use
its own request limits.

```yaml
gui_nginx_tls_profile: |
  ssl_protocols TLSv1.2 TLSv1.3;
  ssl_ciphers ECDHE+AESGCM:ECDHE+CHACHA20;
  ssl_ecdh_curve X25519:secp256r1;
gui_nginx_http_snippet: |
  limit_req_zone $binary_remote_addr zone=gui_per_ip:10m rate=30r/s;
  log_format gui '$remote_addr "$request" $status';
gui_nginx_vhost_snippet: |
  limit_req zone=gui_per_ip burst=60 nodelay;
  client_max_body_size 10250m; # 10 GiB + 10 MiB for multipart overhead
  access_log /var/log/nginx/opennebula-gui.log gui;
```

Dependencies
------------

- opennebula.deploy.opennebula.leader
- opennebula.deploy.helper.certs

Example Playbook
----------------

```yaml
- hosts: frontend
  vars:
    one_fqdn: "nebula.example.io"
    ssl:
      generate_cert: true
      web_server: nginx
      key: /etc/ssl/private/ssl-cert-snakeoil.key
      certchain: /etc/ssl/certs/ssl-cert-snakeoil.pem
    sunstone_views:
      - name: customview
        label: Custom View
        description: A custom view
        groups: [oneadmin, users]
        source_dir: customview/ # "{{ inventory_dir }}/views/customview/" -> "{{ sunstone_views_base_dir }}/customview/"
  roles:
    - role: opennebula.deploy.helper.facts
    - role: opennebula.deploy.gui
```

License
-------

Apache-2.0

Author Information
------------------

[OpenNebula Systems](https://opennebula.io/)
