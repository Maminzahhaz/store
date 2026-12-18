from home.models import Footer

def footer(self):
  footer = Footer.objects.get(title = "main")

  context = {
    "title" : footer.title,
    "companies": footer.companies.all(),
    "adverting_text": footer.adverting_text,
    "helps": footer.helps.all(),
    "shops": footer.shops.all(),
    "socialmedias": footer.socialmedias.all(),
  }
  return context
