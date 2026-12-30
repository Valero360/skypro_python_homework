import uuid
import pytest
from sqlalchemy import Table, MetaData, select


@pytest.fixture
def student_table(engine):
    metadata = MetaData()
    return Table("student", metadata, autoload_with=engine)


class TestStudent:
    """Тесты для таблицы student."""

    def test_add_student(self, session, student_table):
        unique_level = f"TestLevel_{uuid.uuid4().hex[:8]}"
        unique_form = f"TestForm_{uuid.uuid4().hex[:8]}"

        insert_stmt = student_table.insert().values(
            user_id=999999,
            level=unique_level,
            education_form=unique_form,
            subject_id=1,
        )
        session.execute(insert_stmt)
        session.commit()

        select_stmt = select(student_table).where(
            student_table.c.level == unique_level
        )
        found = session.execute(select_stmt).fetchone()
        assert found is not None
        assert found.level == unique_level

        delete_stmt = student_table.delete().where(
            student_table.c.level == unique_level
        )
        session.execute(delete_stmt)
        session.commit()

    def test_update_student(self, session, student_table):
        unique_level = f"TestLevel_{uuid.uuid4().hex[:8]}"
        unique_form = f"TestForm_{uuid.uuid4().hex[:8]}"

        insert_stmt = student_table.insert().values(
            user_id=999998,
            level=unique_level,
            education_form=unique_form,
            subject_id=1,
        )
        session.execute(insert_stmt)
        session.commit()

        new_level = f"Updated_{unique_level}"
        update_stmt = (
            student_table.update()
            .where(student_table.c.level == unique_level)
            .values(level=new_level)
        )
        session.execute(update_stmt)
        session.commit()

        select_stmt = select(student_table).where(
            student_table.c.level == new_level
        )
        found = session.execute(select_stmt).fetchone()
        assert found is not None
        assert found.level == new_level

        delete_stmt = student_table.delete().where(
            student_table.c.level == new_level
        )
        session.execute(delete_stmt)
        session.commit()

    def test_delete_student(self, session, student_table):
        unique_level = f"TestLevel_{uuid.uuid4().hex[:8]}"
        unique_form = f"TestForm_{uuid.uuid4().hex[:8]}"

        insert_stmt = student_table.insert().values(
            user_id=999997,
            level=unique_level,
            education_form=unique_form,
            subject_id=1,
        )
        session.execute(insert_stmt)
        session.commit()

        delete_stmt = student_table.delete().where(
            student_table.c.level == unique_level
        )
        session.execute(delete_stmt)
        session.commit()

        select_stmt = select(student_table).where(
            student_table.c.level == unique_level
        )
        found = session.execute(select_stmt).fetchone()
        assert found is None
