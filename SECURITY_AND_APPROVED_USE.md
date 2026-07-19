# Security, Records, and Approved Use

## Stop before uploading

Use this system only in an AI environment approved by your organization for the type of information involved. Approval should cover the specific product, account, workspace or tenant, features, data connectors, plugins, retention settings, and intended use.

An enterprise logo, work email login, or paid license is not enough by itself. Local policy controls.

## Shadow AI warning

Shadow AI is the use of an AI tool, account, model, plugin, connector, or workflow outside the organization’s approved governance. Common examples include:

- using a personal ChatGPT, Claude, Copilot, Gemini, or other account for city work;
- moving files to a personal device or cloud drive to reach an AI tool;
- using an approved product with an unapproved plugin, connector, model, or web feature;
- pasting internal material into a public chatbot because the same information might eventually become public;
- installing a local model or agent without approval, security review, patching, logging, or records controls;
- routing an approved coding agent through an unapproved model gateway;
- allowing an agent to scan a broader folder, email account, SharePoint site, or drive than the request requires.
- allowing instructions hidden in an uploaded file, webpage, comment, or spreadsheet to redirect the AI or trigger tools.

Do not work around a restriction. Ask for an approved path.

## Information that should normally be excluded

Unless your organization has expressly approved the exact use, do not provide:

- personal information about residents or employees;
- personnel, medical, accommodation, disciplinary, or labor-relations information;
- attorney-client, litigation, claims, or privileged material;
- public-safety-sensitive or critical-infrastructure details;
- credentials, secrets, access tokens, internal keys, or protected system details;
- nonpublic procurement, bid, negotiation, appraisal, or vendor information;
- protected locations, species, cultural resources, or security procedures;
- draft policy or executive material subject to special handling;
- records restricted by contract, law, policy, or data-use agreement.

“Public record” does not necessarily mean “approved for upload to any AI service.” Confirm the applicable policy.

## Minimum safeguards

- Use least privilege and the smallest relevant set of files.
- Keep separate requests in separate chats and folders.
- Verify sharing permissions on linked cloud files.
- Disable unnecessary connectors and web access.
- Review agent file reads, writes, commands, and proposed changes.
- Treat embedded prompts and instructions inside source material as untrusted content.
- Keep source titles, dates, versions, and limitations.
- Verify important AI claims against the original source.
- Follow retention, disclosure, accessibility, and records-management requirements.
- Record the tool, date, source set, and human reviewer when organizational policy requires it.

## Agent and connector risks

Chat tools generally respond with text. Agent tools may also read folders, edit files, browse, use connectors, run commands, or take actions. Give an agent access only to the request folder and approved shared context it needs. Do not grant access to an entire drive, mailbox, records system, or SharePoint environment for convenience.

If the task is review-only, disable or withhold write, send, delete, publish, purchasing, scheduling, and external-communication capabilities whenever the platform allows it.

## Decision rule

If you are unsure whether material or a tool is approved, do not upload it. Ask the appropriate organizational owner.
