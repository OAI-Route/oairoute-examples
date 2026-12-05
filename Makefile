.PHONY: check

check:
	bash -n curl/*.sh
	python -m compileall -q python
	node --check node/chat.mjs
	node --check node/stream.mjs
	node --check node/tools.mjs
