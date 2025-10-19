"""Класс студент"""
class Student:
    def __init__(self, name, age):
        self.name = name
        self._age = age
    
    def get_info(self):
        return f"Студент {self.name}, возраст {self._age}"
    
    # Магические методы
    def __str__(self):
        """для красивого вывода"""
        return f"Студент {self.name}, возраст {self._age}"
    
    def __repr__(self):
        """для технического представления"""
        return f"Student('{self.name}', {self._age})"
    
"""Класс аспирант"""
class GraduateStudent(Student):
    def __init__(self, name, age, research_topic, publications=0):
        super().__init__(name, age)

        self._research_topic = research_topic #тема исследования
        self.__publications = publications    #количество публикаций
    
    def add_publication(self):
        """Увеличивает количество публикаций на 1"""
        self.__publications += 1
    
    def get_publications(self):
        """Возвращает количество публикаций"""
        return self.__publications
    
    def get_info(self):
        """Переопределенный метод get_info"""
        return f"Аспирант {self.name}, возраст {self._age}, тема исследования: {self._research_topic}"
    
    # Магические методы
    def __str__(self):
        """для красивого вывода"""
        return f"Аспирант {self.name}, возраст {self._age}, тема исследования: {self._research_topic}, публикаций: {self.__publications}"
    
    def __repr__(self):
        """для технического представления"""
        return f"GraduateStudent('{self.name}', {self._age}, '{self._research_topic}', {self.__publications})"

"""Класс студенты"""
class StudentManager:
    def __init__(self):
        self._students = []
    
    def add_student(self, student):
        """Добавляет студента"""
        self._students.append(student)
    
    def remove_student(self, student):
        """Удаляет студента"""
        if student in self._students:
            self._students.remove(student)

    def print_all_info(self):
        """полиморфизм"""
        text = "Список студентов:\n"
        n = 0
        for student in self._students:
            n += 1
            text += f"{n}. {student.get_info()}\n"
        print(text)
    
    # Магические методы
    def __str__(self):
        """для красивого вывода"""
        if not self._students:
            return "Студентов нет"
        
        result = "Список студентов:\n"
        n = 0
        for student in self._students:
            n += 1
            result += f"{n}. {student.get_info()}\n"

        return result
    
    def __repr__(self):
        """для технического представления"""
        return f"StudentManager({self._students})"
    
    def __len__(self):
        """Возвращает количество студентов"""
        return len(self._students)
    
    def __getitem__(self, index):
        """Доступ к студентам по индексу"""
        return self._students[index]
    

if __name__ == "__main__":
    # Студент 1
    student1 = Student("Александр Пушкин", 226) 

    # Студент 2
    student2 = Student("Сергей Есенин", 130)

    # Аспирант 1
    grad_student1 = GraduateStudent("Алиса", 8, "Искусственный интеллект")
    grad_student1.add_publication()
    grad_student1.add_publication()

    # Cтуденты
    manager = StudentManager()
    manager.add_student(student1)
    manager.add_student(student2)
    manager.add_student(grad_student1)

    # количество студентов
    print(f"Всего студентов: {len(manager)}")
    print()

    # красивый вывод
    print(manager)

    # по индексу
    print(f"{manager[0]}")
    print(f"{manager[1]}")
    print(f"{manager[2]}")

    # технический вывод
    print()
    print(repr(manager))

    # полиморфизм
    print()
    manager.print_all_info()