from app.security import create_access_token, hash_password, verify_password

# ==========================================
# PASSWORD HASHING
# ==========================================


def test_password_hashing():

    password = "TestPassword@123"

    hashed = hash_password(password)

    assert hashed != password

    assert isinstance(hashed, str)

    assert len(hashed) > 0


# ==========================================
# CORRECT PASSWORD
# ==========================================


def test_correct_password():

    password = "TestPassword@123"

    hashed = hash_password(password)

    assert verify_password(password, hashed) is True


# ==========================================
# INCORRECT PASSWORD
# ==========================================


def test_incorrect_password():

    hashed = hash_password("TestPassword@123")

    assert verify_password("WrongPassword@123", hashed) is False


# ==========================================
# PASSWORD HASH SALTING
# ==========================================


def test_password_hash_salting():

    password = "TestPassword@123"

    first_hash = hash_password(password)

    second_hash = hash_password(password)

    assert first_hash != second_hash


# ==========================================
# JWT TOKEN GENERATION
# ==========================================


def test_create_access_token():

    token = create_access_token(data={"sub": "1"})

    assert isinstance(token, str)

    assert len(token.split(".")) == 3
