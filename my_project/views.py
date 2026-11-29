from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):

    return render(request, 'homepage.html')

def catalog(request):
    products =[
        {
            'id' : '001',
            'name' : 'AWARDS',
            'desc' : 'ASUS Laptop X415 series won the Red Dot Product Design Award 2021, a world-renowned design award.',
            'price' : 289,
            'img' : 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT_2RK1f7ouMWJqgJZppOR024FpsDN7qjMdizF4zr0qpw&s=10'
        },
        {
            'id' : '003',
            'name' : 'ASUS ProArt',
            'desc' : 'ASUS ProArt P16 H7606WX 16inch Touch Ryzen AI 9 64GB RAM 2TB SSD RTX 5090 Nano Black Laptop',
            'price' : 289,
            'img' : 'https://prod.scorptec.com.au/21/613/124487/392036_large.jpg'
        },
        {
            'id' : '002',
            'name' : 'ROG Strix G18 globally',
            'desc' : 'The 2026 ROG Strix G18 pairs up to RTX 5080 graphics with an Intel Core Ultra 9 290HX Plus CPU',
            'price' : 2499,
            'img' : 'https://i.pinimg.com/236x/cb/67/12/cb6712c378cb6d99c234e2ff5049223f.jpg'
        }
        
    ]
    products_pc =[
        {
            'id' : '001',
            'name' : 'ROG Strix G18 globally',
            'desc' : 'The 2026 ROG Strix G18 pairs up to RTX 5080 graphics with an Intel Core Ultra 9 290HX Plus CPU',
            'price' : 2499,
            'img' : 'https://i.pinimg.com/236x/cb/67/12/cb6712c378cb6d99c234e2ff5049223f.jpg'
        },
        {
            'id' : '002',
            'name' : 'Asus ROG Strix GT35 ',
            'desc' : 'Intel Core i9-10900KF and Nvidia GeForce RTX 2080 Ti combine for AAA gaming glory',
            'price' : 1499,
            'img' : 'https://i.pinimg.com/1200x/a2/5f/d5/a25fd525013ac8a2be4bc5825ba27b25.jpg'
        },
        {
            'id' : '003',
            'name' : 'Asus Monitor',
            'desc' : 'This New Asus ROG 540Hz OLED Monitor Looks Perfect for Esports Pros',
            'price' : 250,
            'img' : 'https://i.pinimg.com/236x/7e/e8/2c/7ee82c40478a6d7c991c241332c8ed15.jpg'
        },
        {
            'id' : '004',
            'name' : 'ASUS ROG Theta 7.1',
            'desc' : 'there are some truly good budget options, theres always a higher, more premium segment.',
            'price' : 70,
            'img' : 'https://root-nation.com/wp-content/uploads/2020/04/asus-rog-theta-7-1-79.jpg'
        }
    ]
    context ={'products' : products,
              'pc' : products_pc}
    return render(request, 'catalog.html',context)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def checkout(request):
    return render(request, 'checkout.html')


def detail(request):
    return render(request, 'detail.html')

def qa(request):
    return render(request, 'qa.html')
