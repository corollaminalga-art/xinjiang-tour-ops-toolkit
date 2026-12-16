# New account registration

## Name the stop conditions before you start

- Ask the user which service, display name, handle and email to use before you open any registration page.

- List every step only the user can do, such as a birth date, a password, a code or a tap on their phone, and name each one before you start.

- Confirm the user is present and ready to do those steps now before you trigger any code or confirmation prompt.

- Record the agreed choices in the chat so a retry uses the same choices instead of starting over.

## Keep identity sign in on the user's device

- Check how the service offers sign up and prefer an email form over signing in through an existing identity provider.

- Treat a sign in through Google, Apple or another existing account as a user device step, and do not attempt it from the cloud browser.

- Explain that a cloud browser looks like an unfamiliar device and location to the identity provider, so it can trigger a block or a lock.

- Hand that step to the user on their own browser or phone, and wait for their confirmation that the sign in worked before you continue.

- Do not log in to the user's email or identity account from the cloud browser to fetch a code or to approve a prompt.

## Start verification only when the user is ready

- Start a code or confirmation prompt only after the user confirms they are looking at their phone or inbox.

- Tell the user the exact tap or number to expect and that it expires in minutes, so they act at once instead of searching for it later.

- Ask the user to take over the page themselves for any time limited code, and do not ask them to read the code back to you in chat.

- Stop after one expired prompt and ask the user whether to send a fresh one, instead of sending repeated prompts.

## Recover from a blocked sign in

- Stop retrying at once when a sign in is blocked or a prompt expires, and tell the user the registration has stalled at that step.

- Ask the user to open the security email from the identity provider and check whether the device, time and location match the attempt you made.

- Treat an unrecognized attempt as a reason to change the password, and treat a recognized attempt as a reason to retry from the user's own device.

- Offer the user a choice of retry routes and a time to try again, and do not restart the flow on your own.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prepare the display name, bio and first posts before you start, so the account can be completed in one sitting once sign up succeeds.

- Choose a time when the user can stay with the flow for a few minutes, because a verification prompt can expire while the user is away.
