from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import get_db, get_current_user
from app.auth.models import User
from app.schemas.book import BookCreate, BookUpdate, BookOut, PaginatedBooks
from app.services import book as book_service

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/", response_model=PaginatedBooks)
def list_books(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: str = Query(None),
    db: Session = Depends(get_db),
):
    books, meta = book_service.get_books(db, page=page, limit=limit, filter_status=status)
    return {"data": books, "meta": meta}


@router.get("/{book_id}", response_model=BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = book_service.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("", response_model=BookOut, status_code=201)
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return book_service.create_book(db, book, current_user.id)


@router.put("/{book_id}", response_model=BookOut)
def full_update(
    book_id: int,
    book: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = book_service.get_book_by_id(db, book_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    if existing.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your book")

    updated = book_service.update_book(db, book_id, BookUpdate(**book.model_dump()))
    return updated


@router.patch("/{book_id}", response_model=BookOut)
def partial_update(
    book_id: int,
    book: BookUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = book_service.get_book_by_id(db, book_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    if existing.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your book")

    updated = book_service.update_book(db, book_id, book)
    return updated


@router.delete("/{book_id}", status_code=204)
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = book_service.get_book_by_id(db, book_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    if existing.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your book")

    book_service.soft_delete_book(db, book_id)
    return None