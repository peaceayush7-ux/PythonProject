import pytest
from pydantic import BaseModel, EmailStr, ValidationError, Field

# 1. Standard Python Class Constructor (__init__)
class StandardUser:
    def __init__(self, user_id: int, username: str, email: str, age: int):
        print("--- Standard User Constructor Called ---")
        self.user_id = user_id
        self.username = username
        self.email = email
        self.age = age

    def __repr__(self):
        return f"StandardUser(user_id={self.user_id}, username='{self.username}', email='{self.email}', age={self.age})"


# 2. Pydantic Model (Auto-generates its constructor from BaseModel)
class UserSchema(BaseModel):
    user_id: int
    username: str
    email: EmailStr
    age: int = Field(gt=0, lt=120)

    # 3. Custom Classmethod Constructor (Factory pattern)
    @classmethod
    def create_anonymous(cls, user_id: int, email: str, age: int):
        print("--- Custom Pydantic Factory Constructor Called ---")
        return cls(
            user_id=user_id,
            username="anonymous",
            email=email,
            age=age
        )


if __name__ == "__main__":
    # Demonstration of Standard Class Constructor
    std_user = StandardUser(
        user_id=202,
        username="john_doe",
        email="john@example.com",
        age=25
    )
    print(f"Created: {std_user}\n")

    # Demonstration of Auto-generated Pydantic Constructor
    try:
        pydantic_user = UserSchema(
            user_id=101,
            username="data_tester",
            email="tester@example.com",
            age=30
        )
        print(f"Created Pydantic: {pydantic_user}\n")
    except ValidationError as e:
        print(f"Pydantic constructor failed validation: {e}\n")

    # Demonstration of Custom Factory Constructor
    anon_user = UserSchema.create_anonymous(
        user_id=303,
        email="anon@example.com",
        age=40
    )
    print(f"Created Custom Anonymous: {anon_user}\n")