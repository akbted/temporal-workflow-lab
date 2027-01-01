#### Why imports_passed_through() ? 

Temporal loads your Workflow file inside a sandbox, and imports_passed_through() tells the sandbox to reuse certain imports instead of loading them again.

Why there's a sandbox: if a Worker restarts, Temporal rebuilds a Workflow's state by replaying its code against the Event History. The code must make the same decisions every time, so no clock reads, random numbers or network calls. The Python SDK helps enforce this by re-importing your Workflow file and its imports in an isolated environment for each run, and blocking some unsafe calls.