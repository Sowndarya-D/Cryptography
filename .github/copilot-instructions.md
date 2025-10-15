## Quick orientation

This repository implements a small blockchain-backed secure messaging prototype (Python).
Key modules:
- `crypto_module.py` — RSA keypair generation, RSA(OAEP)+AES hybrid encryption, AES-CFB symmetric ops, signing/verification, SHA256 hashing.
- `blockchain_module.py` — simple proof-of-work chain, `Block` and `Blockchain` classes; default difficulty = 4; stores encrypted messages inside blocks.
- `message_system.py` — `User`, `UserManager`, and `MessageSystem` glue together crypto and blockchain. This is the primary integration surface.
- `secure_messenger.py` — CLI entrypoint (interactive + flags) that exercises `MessageSystem` and persists state under `data/`.

When editing or generating code, prefer small, explicit changes that follow the existing structure (classes + procedural scripts). Avoid introducing frameworks or async unless a clear need exists.

## Project-specific patterns and conventions

- Persistence: runtime state is stored in `data/` by the CLI:
  - `data/blockchain.json` — chain and pending messages (created by `MessageSystem.save_state`).
  - `data/users.json` — public directory and username->id map.
  - Private keys: `data/user_<username>.json` (plain PEMs serialized in JSON). Code assumes these files are present for login flows.

- Message flow: create_message -> MessageSystem adds an encrypted/signed message to `Blockchain.pending_messages` -> `mine_pending_messages` packages pending messages into a mined `Block`.

- Crypto: hybrid RSA->AES scheme. RSA encrypts a 32-byte AES key; AES-CFB encrypts message payload; signatures are RSA-PSS + base64. Functions in `CryptoModule` use PEM strings (not key objects) across the codebase.

## Common development tasks & commands

- Install deps: `pip install -r requirements.txt` (project expects `cryptography`).
- Run the demo / CLI:
  - Interactive: `python secure_messenger.py` (defaults to interactive when no args supplied).
  - Register user: `python secure_messenger.py --register Alice` (creates `data/user_Alice.json`).
  - Mine messages: `python secure_messenger.py --mine` (writes `data/blockchain.json`).

- Run example or tests (scripts are runnable scripts, not pytest suites):
  - Example usage: `python example_usage.py` (creates `example_data/`).
  - Integration test: `python test_secure_messenger.py` and `python test_delete_user.py` (these are self-contained scripts used by maintainers).

## Codegen / PR guidance for AI agents

- Focus on these files when changing message formats or crypto details: `message_system.py`, `crypto_module.py`, and `blockchain_module.py`.
- Keep public/private PEMs serialized as UTF-8 strings (existing code calls `CryptoModule` with PEM strings). If you change serialization, update all callers (UserManager.save/load, secure_messenger CLI persistence).
- When adding new CLI flags, follow `argparse` style in `secure_messenger.py` and keep backward-compatible behavior (the script still supports loading user files by path).

## Examples (copy-paste friendly)

- Create users and save private keys (programmatic):
  ```py
  from message_system import MessageSystem
  ms = MessageSystem()
  alice = ms.user_manager.register_user('Alice')
  ms.user_manager.save_user_private_data(alice, 'data/user_Alice.json')
  ```

- Send then mine:
  ```py
  msg = ms.create_message(alice, bob, 'Hello')
  ms.mine_pending_messages()
  ```

## Integration points & gotchas

- Tests and example scripts rely on the repository creating `data/`, `example_data/`, or `test_data/` directories. Ensure any generated code creates these directories before writing files.
- Private keys are stored unencrypted in JSON files — treat them as sensitive in commits and avoid adding them to VCS.
- The proof-of-work difficulty is a small integer in `Block`/`Blockchain`. Changing it affects test runtime (mining time).

If anything here is ambiguous or you want more detail on a specific area (for example: message JSON schema, test workflows, or where to add a new RPC/CLI command), tell me which part to expand and I will update the file.
