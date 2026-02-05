from contextlib import contextmanager
from typing import Callable
from app.security import hash_password


from app.dto import (
    CategoryCreateDAO,
    CategoryDAO,
    CategoryUpdateDAO,
    ProductCreateDAO,
    ProductDAO,
    ProductUpdateDAO,
    UserCreateDAO,
    UserDAO,
    UserUpdateDAO,
)
from app.repository import (
    CategoryRepository,
    ProductRepository,
    UserRepository,
)


class Service:
    def __init__(self, session_factory: Callable):
        self.session_factory = session_factory

    @contextmanager
    def session_scope(self):
        with self.session_factory() as session:
            yield session

    # User operations
    def create_user(self, dto: UserCreateDAO) -> UserDAO:
        with self.session_scope() as session:
            repo = UserRepository(session)

            # hash the password before saving
            dto.password = hash_password(dto.password)

            return repo.create(dto)

    def list_users(self) -> list[UserDAO]:
        with self.session_scope() as session:
            repo = UserRepository(session)
            return repo.list()

    def update_user(self, user_id: int, dto: UserUpdateDAO) -> UserDAO | None:
        with self.session_scope() as session:
            repo = UserRepository(session)
            if dto.password is not None:
                dto.password = hash_password(dto.password)
            return repo.update(user_id, dto)

    # Category operations
    def create_category(self, dto: CategoryCreateDAO) -> CategoryDAO:
        with self.session_scope() as session:
            repo = CategoryRepository(session)
            return repo.create(dto)

    def list_categories(self) -> list[CategoryDAO]:
        with self.session_scope() as session:
            repo = CategoryRepository(session)
            return repo.list()

    def update_category(
        self, category_id: int, dto: CategoryUpdateDAO
    ) -> CategoryDAO | None:
        with self.session_scope() as session:
            repo = CategoryRepository(session)
            return repo.update(category_id, dto)

    # Product operations
    def create_product(self, dto: ProductCreateDAO) -> ProductDAO:
        with self.session_scope() as session:
            repo = ProductRepository(session)
            return repo.create(dto)

    def list_products(self) -> list[ProductDAO]:
        with self.session_scope() as session:
            repo = ProductRepository(session)
            return repo.list()

    def update_product(
        self, product_id: int, dto: ProductUpdateDAO
    ) -> ProductDAO | None:
        with self.session_scope() as session:
            repo = ProductRepository(session)
            return repo.update(product_id, dto)

