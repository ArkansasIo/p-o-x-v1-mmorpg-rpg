# Class and subclass definitions
class ClassDef:
    def __init__(self, code, display_name, type, subtype, base_growth):
        self.code = code
        self.display_name = display_name
        self.type = type
        self.subtype = subtype
        self.base_growth = base_growth

class SubclassDef:
    def __init__(self, code, class_code, display_name, starter_skills):
        self.code = code
        self.class_code = class_code
        self.display_name = display_name
        self.starter_skills = starter_skills
