# JWT authentication implementation

## Description

Implement JWT-based authentication system for different user profiles (admin, doctor, patient), including user model, authentication endpoints, and protected route dependencies.

## Type

- [x] Task
- [ ] Bug Report
- [x] Feature Request
- [ ] Enhancement
- [ ] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question

## Priority

- [ ] Critical (blocks development/production)
- [x] High (should be addressed soon)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

No authentication system exists. All endpoints are publicly accessible.

## Expected Behavior

Complete authentication system with:
- `User` model with roles (admin, doctor, patient)
- JWT token generation and validation
- Authentication endpoints (`/auth/login`, `/auth/register`)
- Password hashing with bcrypt
- Protected route dependencies
- Role-based access control (RBAC)

## Implementation Steps

### Step 1: Install dependencies

```bash
uv add python-jose[cryptography] passlib[bcrypt]
```

### Step 2: Create User model

Create `app/models/user.py` with:
- `UserBase` schema
- `User` table model with `hashed_password`
- `Role` enum (admin, doctor, patient)

### Step 3: Create authentication endpoints

Create `app/api/v1/auth.py` with:
- `POST /auth/register` - User registration
- `POST /auth/login` - User login (returns JWT token)

### Step 4: Create protected route dependencies

Create `app/core/dependencies.py` with:
- `get_current_user` - Validates JWT and returns user
- `require_role` - Checks user role for access control

## Acceptance Criteria

- [ ] `python-jose[cryptography]` and `passlib[bcrypt]` installed
- [ ] `User` model created with roles
- [ ] `Role` enum defined (admin, doctor, patient)
- [ ] Password hashing implemented with bcrypt
- [ ] `POST /auth/register` endpoint:
  - [ ] Creates user with hashed password
  - [ ] Returns user data (without password)
- [ ] `POST /auth/login` endpoint:
  - [ ] Validates credentials
  - [ ] Returns JWT token
- [ ] `get_current_user` dependency:
  - [ ] Validates JWT token
  - [ ] Returns current user
- [ ] `require_role` dependency:
  - [ ] Checks user role
  - [ ] Raises 403 if insufficient permissions
- [ ] Protected routes can use dependencies
- [ ] JWT tokens work correctly

## Related Issues

- Depends on #015 (Create initial migration) - need User table migration
- Blocks future protected endpoints
- Part of EPIC 9: Authentication and Authorization

## Labels

`task`, `epic-9`, `feature`, `authentication`, `security`, `priority: high`

## References

- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [JWT Authentication](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)
- [python-jose Documentation](https://python-jose.readthedocs.io/)
- [Passlib Documentation](https://passlib.readthedocs.io/)

