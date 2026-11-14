from fastapi import FastAPI, Depends, HTTPException, status, Form
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud, database, auth

app = FastAPI(title="EduSummit API", version="0.1.0", description="Academic AI Workflow Platform")

# CORS - allow frontend dev origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    # Create tables
    models.Base.metadata.create_all(bind=database.engine)
    # Ensure default admin account exists (admin / admin)
    db = database.SessionLocal()
    try:
        crud.create_admin_user(db)
    finally:
        db.close()


# ---- Health ----
@app.get("/api/health", response_model=schemas.HealthOut, tags=["Health"])
def health():
    return {"status": "ok", "service": "edusummit", "version": "0.1.0"}


# ---- Auth ----
@app.post("/api/auth/register", response_model=schemas.UserOut, tags=["Auth"])
def register(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    if crud.get_user_by_username(db, user.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)


@app.post("/api/auth/login", response_model=schemas.Token, tags=["Auth"])
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(database.get_db)):
    user = auth.authenticate_user(db, username, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/api/auth/me", tags=["Auth"])
def me(current_user: models.User = Depends(auth.get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "username": current_user.username,
        "is_active": current_user.is_active,
        "is_admin": current_user.is_admin,
        "created_at": current_user.created_at.isoformat() if current_user.created_at else None,
    }





# ---- Categories ----
@app.get("/api/categories", response_model=list[schemas.CategoryOut], tags=["Categories"])
def list_categories(db: Session = Depends(database.get_db)):
    return crud.get_categories(db)


@app.post("/api/categories", response_model=schemas.CategoryOut, tags=["Categories"])
def create_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    return crud.create_category(db, category)


# ---- Tools ----
@app.get("/api/tools", response_model=list[schemas.ToolOut], tags=["Tools"])
def list_tools(
    skip: int = 0,
    limit: int = 100,
    category_id: int = None,
    search: str = None,
    db: Session = Depends(database.get_db),
):
    return crud.get_tools(db, skip=skip, limit=limit, category_id=category_id, search=search)


@app.get("/api/tools/{tool_id}", response_model=schemas.ToolOut, tags=["Tools"])
def get_tool(tool_id: int, db: Session = Depends(database.get_db)):
    tool = crud.get_tool(db, tool_id)
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return tool


@app.post("/api/tools", response_model=schemas.ToolOut, tags=["Tools"])
def create_tool(
    tool: schemas.ToolCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    return crud.create_tool(db, tool)


@app.put("/api/tools/{tool_id}", response_model=schemas.ToolOut, tags=["Tools"])
def update_tool(
    tool_id: int,
    tool_update: schemas.ToolUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    tool = crud.update_tool(db, tool_id, tool_update)
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return tool


@app.delete("/api/tools/{tool_id}", tags=["Tools"])
def delete_tool(
    tool_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    ok = crud.delete_tool(db, tool_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Tool not found")
    return {"ok": True}


# ---- Skills ----
@app.get("/api/skills", response_model=list[schemas.SkillOut], tags=["Skills"])
def list_skills(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return crud.get_skills(db, skip=skip, limit=limit)


@app.post("/api/skills", response_model=schemas.SkillOut, tags=["Skills"])
def create_skill(
    skill: schemas.SkillCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    return crud.create_skill(db, skill)


# ---- MCP Servers ----
@app.get("/api/mcp-servers", response_model=list[schemas.MCPServerOut], tags=["MCP"])
def list_mcp_servers(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return crud.get_mcp_servers(db, skip=skip, limit=limit)


@app.post("/api/mcp-servers", response_model=schemas.MCPServerOut, tags=["MCP"])
def create_mcp_server(
    server: schemas.MCPServerCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_admin),
):
    return crud.create_mcp_server(db, server)


# ---- Seed ----
@app.post("/api/seed", tags=["Admin"])
def seed_data(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.require_admin)):
    from . import seed
    seed.seed(db)
    return {"ok": True, "message": "Seed data loaded"}
