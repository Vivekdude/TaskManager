from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.database import get_db
from app.models import Task, Board, User
from app.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.services.auth import get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/board/{board_id}", response_model=list[TaskResponse])
async def get_tasks_by_board(board_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Task)
        .options(selectinload(Task.assignees), selectinload(Task.labels))
        .where(Task.board_id == board_id)
        .order_by(Task.position)
    )
    return result.scalars().all()


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Task)
        .options(selectinload(Task.assignees), selectinload(Task.labels))
        .where(Task.id == task_id)
    )
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.post("/", response_model=TaskResponse)
async def create_task(task_data: TaskCreate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    # Get max position in board
    result = await db.execute(
        select(Task).where(Task.board_id == task_data.board_id).order_by(Task.position.desc())
    )
    last_task = result.scalars().first()
    position = (last_task.position + 1) if last_task else 0

    task = Task(
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        due_date=task_data.due_date,
        board_id=task_data.board_id,
        position=position,
    )
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task_data: TaskUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Task)
        .options(selectinload(Task.assignees), selectinload(Task.labels))
        .where(Task.id == task_id)
    )
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    for key, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, key, value)

    await db.commit()
    await db.refresh(task)
    return task


@router.delete("/{task_id}")
async def delete_task(task_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    await db.delete(task)
    await db.commit()
    return {"message": "Task deleted"}


@router.post("/{task_id}/move")
async def move_task(task_id: int, board_id: int, position: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update positions of other tasks
    if task.board_id == board_id:
        # Moving within same board
        if position > task.position:
            await db.execute(
                Task.__table__.update()
                .where(Task.board_id == board_id, Task.position > task.position, Task.position <= position)
                .values(position=Task.position - 1)
            )
        else:
            await db.execute(
                Task.__table__.update()
                .where(Task.board_id == board_id, Task.position >= position, Task.position < task.position)
                .values(position=Task.position + 1)
            )
    else:
        # Moving to different board
        await db.execute(
            Task.__table__.update()
            .where(Task.board_id == board_id, Task.position >= position)
            .values(position=Task.position + 1)
        )

    task.board_id = board_id
    task.position = position
    await db.commit()
    return {"message": "Task moved"}


@router.post("/{task_id}/assign/{user_id}")
async def assign_user(task_id: int, user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Task).options(selectinload(Task.assignees)).where(Task.id == task_id)
    )
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user not in task.assignees:
        task.assignees.append(user)
        await db.commit()
    return {"message": "User assigned"}
