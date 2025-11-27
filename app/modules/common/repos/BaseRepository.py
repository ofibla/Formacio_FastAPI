# get(id)
# list()
# create(obj)
# update(obj)
# delete(id)
from app.config import db
from sqlalchemy.orm import Session

class BaseRepository:
    def __init__(self,session:Session, model):
        self.session = session
        self.model = model

    def get(self, id):
        return db.session.query(self.model).get(id)
    
    def list(self):
        return db.session.query(self.model).all()
    
    def create(self, obj):
        obj_data = obj.model_dump()
        new_obj = self.model(**obj_data)
        db.session.add(new_obj)
        db.session.commit()
        db.session.refresh(new_obj)
        return new_obj
    
    def update(self, id, input):
        obj_data = input.model_dump(exclude_unset=True)
        db.session.query(self.model).filter_by(id=id).update(obj_data)
        db.session.commit()
        return self.get(id)
    
    def delete(self, id):
        obj = self.get(id)
        if obj:
            db.session.delete(obj)
            db.session.commit()
        return obj