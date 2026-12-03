from pydantic import BaseModel, ConfigDict, Field

class PostBase(BaseModel):
	title: str = Field(min_length=1, max_length=100)
	content: str = Field(min_length=1)
	author: str = Field(min_length=1, max_length=50)

class PostCreate(PostBase):
	pass

class PostResponse(PostBase):
	model_config = ConfigDict(from_attributes=True) # allows reading from object with . notation like: post.id

	id: int
	date_posted: str # change later