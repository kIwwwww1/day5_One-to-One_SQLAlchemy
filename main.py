from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, Session, relationship

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres')
Base = declarative_base()

class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    position = Column(String)

    passport = relationship('Passport', back_populates='employee', uselist=False)

class Passport(Base):
    __tablename__ = 'passports'

    id = Column(Integer, primary_key=True)
    number = Column(Integer, unique=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), unique=True)

    employee = relationship('Employee', back_populates='passport')

Base.metadata.create_all(engine)

def create_employees():
    employees = [
            Employee(name='Danil', position='C', passport=Passport(number=61253)),
            Employee(name='Vica', position='A', passport=Passport(number=820521)),
            Employee(name='Mary', position='A'),
            Employee(name='Kirill', position='B', passport=Passport(number=285941)),]
    
    with Session(engine) as session:
        session.add_all(employees)
        session.commit()
        print('Сотрудники добавлены')

def get_name_for_passport():
    user_id = int(input('Введите id сотрудника: '))
    with Session(engine) as session:
        try:
            emp = session.query(Employee).filter_by(id=user_id).first()
            print(f'Паспорт сотрудника {emp.name}: {emp.passport.number}')
        except Exception:
            print('Сотрудник не найден')

def get_eml_on_passp():
    user_passp = int(input('Введите Паспорт сотрудника: '))
    try:
        with Session(engine) as session:
            emp = session.query(Passport).filter_by(number=user_passp).first()
            print(f'Паспорт: {emp.number} == Сотрудник {emp.employee.name}')
    except Exception:
        print('Сотрудник не найден')

if __name__ == '__main__':
    create_employees()
    get_name_for_passport()
    get_eml_on_passp()