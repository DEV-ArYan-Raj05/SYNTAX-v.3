"""Install an external module and
use it to perform an operation of your interest."""
import faker
fake = faker.Faker()    
print(fake.name())