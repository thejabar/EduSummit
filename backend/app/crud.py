from . import models, schemas
from .auth import get_password_hash
from sqlalchemy.orm import Session


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=get_password_hash(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_admin_user(db: Session):
    """Create default admin/admin account if none exists."""
    admin = get_user_by_username(db, "admin")
    if admin:
        return admin
    admin_user = models.User(
        email="admin@edusummit.local",
        username="admin",
        hashed_password=get_password_hash("admin"),
        is_active=True,
        is_admin=True,
    )
    db.add(admin_user)
    db.commit()
    db.refresh(admin_user)
    return admin_user


def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    for field, value in user_update.model_dump(exclude_unset=True).items():
        if field == "password" and value:
            value = get_password_hash(value)
        setattr(db_user, field, value)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()


def get_category_by_slug(db: Session, slug: str):
    return db.query(models.Category).filter(models.Category.slug == slug).first()


def get_categories(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Category).offset(skip).limit(limit).all()


def create_category(db: Session, category: schemas.CategoryCreate):
    db_cat = models.Category(**category.model_dump())
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat


def get_tool(db: Session, tool_id: int):
    return db.query(models.Tool).filter(models.Tool.id == tool_id).first()


def get_tools(db: Session, skip: int = 0, limit: int = 100, category_id: int = None, search: str = None):
    query = db.query(models.Tool)
    if category_id:
        query = query.filter(models.Tool.category_id == category_id)
    if search:
        query = query.filter(models.Tool.name.ilike(f"%{search}%"))
    return query.offset(skip).limit(limit).all()


def create_tool(db: Session, tool: schemas.ToolCreate):
    db_tool = models.Tool(**tool.model_dump())
    db.add(db_tool)
    db.commit()
    db.refresh(db_tool)
    return db_tool


def update_tool(db: Session, tool_id: int, tool_update: schemas.ToolUpdate):
    db_tool = get_tool(db, tool_id)
    if not db_tool:
        return None
    for field, value in tool_update.model_dump(exclude_unset=True).items():
        setattr(db_tool, field, value)
    db.commit()
    db.refresh(db_tool)
    return db_tool


def delete_tool(db: Session, tool_id: int):
    db_tool = get_tool(db, tool_id)
    if not db_tool:
        return False
    db.delete(db_tool)
    db.commit()
    return True


def get_skills(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Skill).offset(skip).limit(limit).all()


def create_skill(db: Session, skill: schemas.SkillCreate):
    db_skill = models.Skill(**skill.model_dump())
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill


def get_mcp_servers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.MCPServer).offset(skip).limit(limit).all()


def create_mcp_server(db: Session, server: schemas.MCPServerCreate):
    db_server = models.MCPServer(**server.model_dump())
    db.add(db_server)
    db.commit()
    db.refresh(db_server)
    return db_server


def get_collections_by_user(db: Session, user_id: int):
    return db.query(models.Collection).filter(models.Collection.user_id == user_id).all()


def create_collection(db: Session, collection: schemas.CollectionCreate, user_id: int):
    db_collection = models.Collection(**collection.model_dump(), user_id=user_id)
    db.add(db_collection)
    db.commit()
    db.refresh(db_collection)
    return db_collection


def create_rating(db: Session, rating: schemas.RatingCreate, tool_id: int, user_id: int):
    db_rating = models.Rating(**rating.model_dump(), tool_id=tool_id, user_id=user_id)
    db.add(db_rating)
    db.commit()
    db.refresh(db_rating)
    return db_rating


def get_tool_average_rating(db: Session, tool_id: int):
    from sqlalchemy import func
    result = db.query(
        models.Rating.tool_id,
        func.avg(models.Rating.score).label("avg_score"),
        func.count(models.Rating.id).label("count"),
    ).filter(models.Rating.tool_id == tool_id).group_by(models.Rating.tool_id).first()
    if not result:
        return None
    return {"avg_score": round(float(result.avg_score), 2), "count": result.count}
