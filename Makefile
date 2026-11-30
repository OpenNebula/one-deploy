SHELL := $(shell which bash)
SELF  := $(patsubst %/,%,$(dir $(abspath $(firstword $(MAKEFILE_LIST)))))

HATCH_BIN ?= $(shell command -v hatch)

ifneq ($(strip $(HATCH_BIN)),)
ENV_RUN      = $(HATCH_BIN) env run -e $(1) --
ENV_DEFAULT := $(shell $(HATCH_BIN) env find default)
endif

I         ?= $(SELF)/inventory/example.yml
INVENTORY ?= $(I)

T    ?=
TAGS ?= $(T)

S         ?=
SKIP_TAGS ?= $(S)

V       ?= vv
VERBOSE ?= $(V)

export

# Make sure we source ANSIBLE_ settings from ansible.cfg exclusively.
unexport $(filter ANSIBLE_%,$(.VARIABLES))

.PHONY: all

all: main

.PHONY: infra pre ceph site main upgrade

infra pre ceph site main upgrade: _TAGS      := $(if $(TAGS),-t $(TAGS),)
infra pre ceph site main upgrade: _SKIP_TAGS := $(if $(SKIP_TAGS),--skip-tags $(SKIP_TAGS),)
infra pre ceph site main upgrade: _VERBOSE   := $(if $(VERBOSE),-$(VERBOSE),)
infra pre ceph site main upgrade: _ASK_VAULT := $(if $(findstring $$ANSIBLE_VAULT;,$(file < $(INVENTORY))),--ask-vault-pass,)

ifdef ENV_DEFAULT
$(ENV_DEFAULT):
	$(HATCH_BIN) env create default
endif

infra pre ceph site main upgrade: $(ENV_DEFAULT)
	cd $(SELF)/ && \
	$(call ENV_RUN,default) ansible-playbook $(_VERBOSE) -i $(INVENTORY) $(_ASK_VAULT) $(_TAGS) $(_SKIP_TAGS) opennebula.deploy.$@

.PHONY: requirements requirements-hatch requirements-python requirements-galaxy clean-requirements

requirements: requirements-$(if $(ENV_RUN),hatch,python) requirements-galaxy

requirements-hatch: $(SELF)/pyproject.toml $(ENV_DEFAULT)

requirements-python: $(SELF)/requirements.txt
	pip3 install --requirement $<

requirements-galaxy: $(SELF)/requirements.yml $(ENV_DEFAULT)
	$(call ENV_RUN,default) ansible-galaxy collection install --requirements-file $< --collections-path $(SELF)/ansible_collections

clean-requirements:
	find $(SELF)/ansible_collections/ -mindepth 1 -maxdepth 1 -type d ! -name opennebula -exec rm -rf {} +
	$(if $(ENV_DEFAULT),$(HATCH_BIN) env remove default,)

.PHONY: test test-plugins

test: test-plugins

test-plugins: $(ENV_DEFAULT)
	cd $(SELF)/ && $(call ENV_RUN,default) python -m unittest discover -s tests/unit/ -v

.PHONY: lint lint-plugins lint-plugins-fix lint-ansible

lint: lint-plugins lint-ansible

lint-plugins: $(ENV_DEFAULT)
	cd $(SELF)/ && $(call ENV_RUN,default) ruff check plugins/ tests/unit/

lint-plugins-fix: $(ENV_DEFAULT)
	cd $(SELF)/ && $(call ENV_RUN,default) ruff check plugins/ tests/unit/ --fix --unsafe-fixes

lint-ansible: $(ENV_DEFAULT)
	cd $(SELF)/ && $(call ENV_RUN,default) ansible-lint roles/ playbooks/

.PHONY: packaging-lock packaging-sync

packaging-lock:
	cd $(SELF)/packaging/ && uv lock --upgrade

packaging-sync:
	cd $(SELF)/packaging/ && uv sync --no-install-project --frozen
