from sqlalchemy import create_engine, Integer, select, Table, Column, ForeignKey, delete
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

class Base(DeclarativeBase):
    pass


engine = create_engine("sqlite:///shop.db", echo=False)

product_category = Table(
    "product_category",
    Base.metadata,
    Column("product_id", Integer, ForeignKey("products.id")),
    Column("category_id", Integer, ForeignKey("categories.id"))
)


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    nomi: Mapped[str]
    narxi: Mapped[float]
    miqdori: Mapped[int]

    categories: Mapped[list["Category"]] = relationship(secondary=product_category, back_populates="products")


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    nomi: Mapped[str]

    products: Mapped[list["Product"]] = relationship(secondary=product_category, back_populates="categories")


Base.metadata.create_all(bind=engine)


with Session(engine) as session:
    session.execute(delete(Product))
    session.execute(delete(Category))
    session.commit()


    cat1 = Category(nomi="Elektronika")
    cat2 = Category(nomi="Smartfonlar")
    cat3 = Category(nomi="Aksessuarlar")
    cat4 = Category(nomi="Chegirmalar")


    p1 = Product(nomi="iPhone 15 Pro", narxi=1200, miqdori=10)
    p1.categories.append(cat1)
    p1.categories.append(cat2)

    p2 = Product(nomi="Galaxy S24 Ultra", narxi=1100, miqdori=5)
    p2.categories.append(cat1)
    p2.categories.append(cat2)
    p2.categories.append(cat4)

    p3 = Product(nomi="AirPods Pro", narxi=250, miqdori=30)
    p3.categories.append(cat1)
    p3.categories.append(cat3)

    p4 = Product(nomi="G'ilof", narxi=15, miqdori=100)
    p4.categories.append(cat3)
    p4.categories.append(cat4)

    p5 = Product(nomi="Powerbank", narxi=45, miqdori=50)
    p5.categories.append(cat1)
    p5.categories.append(cat3)
    p5.categories.append(cat4)

    session.add_all([cat1, cat2, cat3, cat4, p1, p2, p3, p4, p5])
    session.commit()



with Session(engine) as session:
    stmt = select(Product)
    products = session.execute(stmt).scalars().all()
    print("barcha productlarni categorylari bilan chiqarish")
    for p in products:
        print(p.nomi, p.narxi, sep=" | ")
        print(", ".join([cat.nomi for cat in p.categories]))


with Session(engine) as session:
    stmt = select(Category)
    categories = session.execute(stmt).scalars().all()
    print("\nbarcha categorylarni productlari bilan chiqarish")
    for c in categories:
        print(c.nomi)
        print(", ".join([prod.nomi for prod in c.products]))



with Session(engine) as session:
    stmt = select(Category).where(Category.nomi == "Aksessuarlar")
    category = session.execute(stmt).scalar_one_or_none()
    print("\nma’lum category ichidagi productlarni chiqarish")
    print(category.nomi, "ichidagilar:")
    for p in category.products:
        print(p.nomi, p.narxi, sep=" | ")

with Session(engine) as session:
    stmt = select(Product).where(Product.nomi == "Powerbank")
    product = session.execute(stmt).scalar_one_or_none()
    print("\nma’lum productning barcha categorylarini chiqarish")
    print(product.nomi, "tegishli kategoriyalar:")
    print(", ".join([cat.nomi for cat in product.categories]))