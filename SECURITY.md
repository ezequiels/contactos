# Security Notice

## ⚠️ IMPORTANT: Secret Key Rotation Required

**Date**: November 7, 2025

### Issue
In commit `3c2abc8`, the SECRET_KEY was accidentally hardcoded in `docker-compose.yml` and pushed to the public repository. This has been fixed in a subsequent commit.

### Action Required
**If you deployed using the exposed secret key**, you must rotate it immediately:

1. **Generate a new secret key:**
   ```bash
   openssl rand -hex 32
   ```

2. **Update your `.env` file:**
   ```bash
   SECRET_KEY=your_new_generated_key_here
   ```

3. **Restart your containers:**
   ```bash
   docker-compose down
   docker-compose up -d
   ```

4. **All existing JWT tokens will be invalidated** - users will need to log in again.

### Exposed Key (DO NOT USE)
```
ff7d7b83497fd3a4569e5e3afe962f9201c18c4d1f03d95011a76c492aeeef37
```

If you used this key in production, rotate it immediately.

### Current Best Practice
- ✅ SECRET_KEY now loaded from `.env` file
- ✅ `.env` file is in `.gitignore`
- ✅ `.env.example` contains placeholder only
- ✅ Docker Compose uses `env_file` directive

## Reporting Security Issues

If you discover a security vulnerability, please email: [your-email@example.com]

Do not open public issues for security vulnerabilities.
