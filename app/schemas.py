from enum import Enum
from pydantic import BaseModel,Field
from typing import Optional


class IssuePriority(str,Enum):    # to define fixed set of values for priority
    low ="low"
    medium ="medium"
    high ="high"

class IssueStatus(str,Enum):           # to define fixed set of values for status
    open ="open"
    in_progress ="in_progress"
    closed ="closed"

class IssueCreate(BaseModel):         # to define the structure of data when creating an issue
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=8, max_length=200)
    priority: IssuePriority
    status: IssueStatus

class updateIssue(BaseModel):         # to define the structure of data when updating an issue
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, min_length=8, max_length=200)
    priority: Optional[IssuePriority]=None
    status: Optional[IssueStatus]=None


class issueOut(BaseModel):       # to define the structure of data when returning an issue to client
    id:str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus

