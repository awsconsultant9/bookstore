
# run this script like python -m scripts.load_data
import uuid
from faker import Faker
import factory
from models import users, books, orders, orderitems
  # Or your actual session dependency
from sqlalchemy.orm import Session
from datetime import datetime
import random


fake = Faker()

# Create a shared DB session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/onlinestore"  # Notice: No `+asyncpg`

sync_engine = create_engine(DATABASE_URL)
SyncSessionLocal = sessionmaker(bind=sync_engine)
db = SyncSessionLocal()


# === FACTORIES ===

class UserFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = users.User
        sqlalchemy_session = db

    id = factory.LazyFunction(uuid.uuid4)
    name = factory.Faker("name")
    email = factory.Faker("email")


class BookFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = books.Book
        sqlalchemy_session = db

    id = factory.LazyFunction(uuid.uuid4)
    title = factory.Faker("sentence", nb_words=3)
    author = factory.Faker("name")
    price = factory.Faker("pydecimal", left_digits=2, right_digits=2, positive=True)
    stock = factory.Faker("random_int", min=1, max=50)


class OrderFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = orders.Order
        sqlalchemy_session = db

    id = factory.LazyFunction(uuid.uuid4)
    user_id = factory.LazyAttribute(lambda o: random.choice(user_ids))
    order_date = factory.LazyFunction(datetime.utcnow)
    status = factory.Iterator(["pending", "shipped", "cancelled"])


class OrderItemFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = orderitems.OrderItem
        sqlalchemy_session = db

    id = factory.LazyFunction(uuid.uuid4)
    order_id = factory.LazyAttribute(lambda o: random.choice(order_ids))
    book_id = factory.LazyAttribute(lambda o: random.choice(book_ids))
    quantity = factory.Faker("random_int", min=1, max=5)
    unit_price = factory.Faker("pydecimal", left_digits=2, right_digits=2, positive=True)


# === SEEDING LOGIC ===

def seed():
    print("Seeding database...")

    global user_ids, book_ids, order_ids
    user_ids = []
    book_ids = []
    order_ids = []

    # Create Users
    users = UserFactory.create_batch(100)
    user_ids = [u.id for u in users]
    db.commit()

    # Create Books
    books = BookFactory.create_batch(300)
    book_ids = [b.id for b in books]
    db.commit()

    # Create Orders
    orders = OrderFactory.create_batch(500)
    order_ids = [o.id for o in orders]
    db.commit()

    # Create Order Items
    OrderItemFactory.create_batch(200)

    db.commit()
    print("✅ Seeding complete.")


if __name__ == "__main__":
    seed()
