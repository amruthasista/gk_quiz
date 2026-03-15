print('welcome to the QUIZ!')
questions=[
    {
        'question':'what is the square of 15?',
        'options':['a.125','b.225','c.145','d.150'],
        'answer':'b'
    },
    {
        'question':'what is the wonder of India?',
        'options':['a.Eiffel tower','b.Grand canyon','c.Taj Mahal','d.Huron river'],
        'answer':'c'
    },
    {
        'question':'which one of these is not a data type? list, boolean, float or string?',
        'options':['a.list','b.boolean','c.float','d.string'],
        'answer':'a'
    },
    {
        'question':'how many elements are in the periodic table?',
        'options':['a.132','b.104','c.127','d.118'],
        'answer':'d'
    },
    {
        'question':'what is the process of liquid changing into gas?',
        'options':['a.evaporation','b.sublimation','c.codensation','d.freezing'],
        'answer':'a'
    },
    {
        'question':'what is the largest organ in your body?',
        'options':['a.small intestine','b.liver','c.skin','d.large intestine'],
        'answer':'c'
    }
]

score=0
for i in questions:
    print(i['question'])
    for j in i['options']:
        print(j)
    ans=input('enter your answer: (a,b,c,d):')
    if ans==i['answer']:
        print('correct')
        score=score+1
    else:
        print('wrong, the correct answer is',i['answer'])
print('you got',score,'out of 6')