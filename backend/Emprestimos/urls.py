from rest_framework.routers import SimpleRouter
from .views import EmprestimosViewSet

router = SimpleRouter()
router.register('emprestimos', EmprestimosViewSet)

urlpatterns = router.urls
