from typing import List, Optional
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    address: Address   # Use Address model instead of str


class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List["Comment"]] = None   # Recursive relationship


Comment.model_rebuild()  # Allow forward reference


# Example User
user = User(
    id=1,
    name="Haseeb Ali",
    address=Address(
        street="Some Street",
        city="Lahore",
        postal_code="05475"
    )
)


# Example Comment with replies
comment = Comment(
    id=1,
    content="This is a main comment",
    replies=[
        Comment(id=2, content="reply 1"),
        Comment(id=3, content="reply 2"),
    ]
)


print(user)
print(comment)
