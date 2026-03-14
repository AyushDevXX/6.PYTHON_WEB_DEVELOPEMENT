# Authentication in Flask Application

This document outlines how authentication is implemented in the Flask application using JWT (JSON Web Tokens).

## Overview of JWT
JWT is a compact, URL-safe means of representing claims to be transferred between two parties. The claims in a JWT are encoded as a JSON object that is used as the payload of a JSON Web Signature (JWS) structure or as the plaintext of a JSON Web Encryption (JWE) structure, enabling the claims to be digitally signed or integrity protected with a Message Authentication Code (MAC) and/or encrypted.

## Authentication Routes

### 1. User Registration (`/register`)
- **Method**: POST
- **Request Body**: 
  ```json
  {
    "name": "User Name",
    "email": "user@example.com",
    "password": "userpassword"
  }
  ```
- **Description**: 
  - Accepts user details and validates the input.
  - Checks if the user already exists in the database.
  - Hashes the password and stores the user in the database.
  - Returns a success message upon successful registration.

### 2. User Login (`/login`)
- **Method**: POST
- **Request Body**: 
  ```json
  {
    "email": "user@example.com",
    "password": "userpassword"
  }
  ```
- **Description**: 
  - Validates input and checks if the user exists.
  - Verifies the password.
  - Generates access and refresh tokens.
  - Sets the tokens as cookies in the response.

### 3. Logout (`/logout`)
- **Method**: GET
- **Description**: 
  - Unsets the JWT cookies to log the user out.

### 4. Protected Route (`/protected`)
- **Method**: GET
- **Description**: 
  - Requires a valid JWT token to access.
  - Retrieves the current user's identity and returns a welcome message.

### 5. Token Refresh (`/refresh`)
- **Method**: POST
- **Description**: 
  - Requires a valid refresh token to generate a new access token.
  - Returns the new access token in the response.

## Conclusion
This authentication mechanism ensures that user credentials are securely handled and that users can maintain sessions through JWTs, which are stored as cookies.
