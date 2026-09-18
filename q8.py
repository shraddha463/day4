class Father:
    def father_quality(self):
        print("Father is hardworking")


class Mother:
    def mother_quality(self):
        print("Mother is caring")


class Child(Father, Mother):
    def child_quality(self):
        print("Child is intelligent")


child = Child()

child.father_quality()
child.mother_quality()
child.child_quality()