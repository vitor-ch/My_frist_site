from django.shortcuts import render
from django.http import HttpResponse

def site_app(request):
    return render(request, 'site.html')
from django.shortcuts import render

def index(request):
    item = {
        'name': 'Carrinho de cortar grama',
        'message': 'Carrinho de cortar grama disponível para locação.',
    }
    return render(request, 'index.html', {'item': item})

def chamar_site1(resquest):
    return HttpResponse(""" Termos de Uso

Bem-vindo ao nosso site! Ao acessar e usar este site, você concorda com os seguintes termos de uso:

Natureza do Site

Este site é uma plataforma de amostra de nossos produtos. Nenhum dado pessoal dos clientes será salvo, e não serão utilizadas cookies para coletar informações dos usuários.

Uso do Site

O conteúdo do site é fornecido apenas para fins informativos e de visualização. Você não deve usar as informações apresentadas de maneira que possa causar danos ao site ou a terceiros.

Propriedade Intelectual

Todo o conteúdo, incluindo textos, imagens, gráficos e logotipos, é protegido por direitos autorais e outras leis de propriedade intelectual. A reprodução, distribuição ou modificação de qualquer conteúdo deste site é proibida sem a autorização prévia e por escrito dos proprietários.

Limitação de Responsabilidade

Embora nos esforcemos para garantir que todas as informações apresentadas no site sejam precisas e atualizadas, não garantimos a precisão, integridade ou atualidade do conteúdo. O uso das informações fornecidas é de responsabilidade exclusiva do usuário.

Alterações nos Termos de Uso

Reservamo-nos o direito de modificar estes termos de uso a qualquer momento. Quaisquer alterações serão publicadas nesta página, e o uso contínuo do site constituirá sua aceitação dos termos modificados.

Contato

Se você tiver alguma dúvida sobre estes termos de uso, por favor, entre em contato conosco através das informações fornecidas na seção de contato do site.""")

def chamar_site2(request):
    return HttpResponse("""Propriedade Intelectual

Todo o conteúdo deste site, incluindo, mas não se limitando a, textos, imagens, gráficos, logotipos, ícones, sons, vídeos e software, é de propriedade da GKSA, uma empresa especializada em manutenção industrial e venda de ferramentas e máquinas industriais, ou de seus licenciantes e está protegido por leis de direitos autorais e outras leis de propriedade intelectual.

Você não pode reproduzir, distribuir, modificar, exibir ou criar trabalhos derivados de qualquer conteúdo deste site sem a autorização prévia e por escrito da GKSA. O uso não autorizado do conteúdo pode violar leis de direitos autorais, marcas registradas e outras regulamentações.

As marcas, logotipos e nomes comerciais exibidos neste site são de propriedade exclusiva da GKSA ou de seus respectivos proprietários. Nenhum direito ou licença para usar qualquer marca registrada é concedido ou implícito pelo uso deste site.""")