# core: copied from loopsmith

`agent_local.py` and `test_tools.py` are copied unchanged from
[loopsmith](https://github.com/kislay98/loopsmith) at commit
`b214b53ea861f2006c21b49ff02742ca00823f7d` ("Treat bash calls as run_bash; trim at 200k chars").

colony does not import loopsmith. It changes the loop's behaviour from `colony.py` by
replacing a few of its module globals per wake (client, model, tools, file and sandbox
fences), so these files stay identical to the source and can be diffed against it.

    python3 -m pytest core/
