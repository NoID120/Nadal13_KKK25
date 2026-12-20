from animal import Animal, Cat, Dog

my_cat = Cat("Kitty")
my_dog = Dog("Riff")

neighbours_dog = Dog("Jass")

my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)

my_cat.cat_sees(my_dog)