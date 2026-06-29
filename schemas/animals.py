from pydantic import BaseModel

class Animal(BaseModel):
    name: str
    avg_weight: int
    predator: bool
    description: str


animal_list = [
    Animal(
        name="Бегемот",
        avg_weight=1800,
        predator=False,
        description="Крупное травоядное млекопитающее, большую часть времени проводящее в воде."
    ),
    Animal(
        name="Морж",
        avg_weight=1200,
        predator=True,
        description="Крупное морское млекопитающее с длинными клыками, обитающее в арктических морях."
    ),
    Animal(
        name="Утконос",
        avg_weight=2,
        predator=True,
        description="Уникальное яйцекладущее млекопитающее, сочетающее признаки птиц и млекопитающих."
    ),
    Animal(
        name="Бинтуронг",
        avg_weight=20,
        predator=True,
        description="Редкое древесное млекопитающее из Юго-Восточной Азии, известное запахом попкорна."
    ),
    Animal(
        name="Трубкозуб",
        avg_weight=65,
        predator=False,
        description="Ночное африканское млекопитающее, питающееся преимущественно муравьями и термитами."
    ),
    Animal(
        name="Леопард",
        avg_weight=70,
        predator=True,
        description="Крупный представитель семейства кошачьих, отличающийся пятнистым окрасом и скрытным образом жизни."
    )
]