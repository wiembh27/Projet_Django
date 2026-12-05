from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView, TokenObtainPairView

from ExpeditionApp.api_views import ExpeditionViewSet
from VehiculeApp.api_views import VehiculeViewSet
from EntrepriseApp.health_check import health_check_view
from EntrepriseApp.views import home, InscriptionView


class TransConnectAdminSite(admin.AdminSite):

    def get_urls(self):
        urls_personnalisees = [
            path(
                'health-check/',
                self.admin_view(health_check_view),
                name='health_check'
            ),
        ]
        return urls_personnalisees + super().get_urls()


admin_site = TransConnectAdminSite(name='admin')
admin_site.site_header = "TransConnect — Administration"
admin_site.site_title = "TransConnect Admin"
admin_site.index_title = "Tableau de bord des opérations"

for model, model_admin in admin.site._registry.items():
    admin_site.register(model, type(model_admin))


router = DefaultRouter()
router.register("expeditions", ExpeditionViewSet)
# GET /api/expeditions/
# POST /api/expeditions/
# PUT /api/expeditions/<id>/
# DELETE /api/expeditions/<id>/

router.register("vehicules", VehiculeViewSet)
# GET /api/vehicules/
# POST /api/vehicules/
# PUT /api/vehicules/<id>/
# DELETE /api/vehicules/<id>/


urlpatterns = [
    path('', home, name='accueil'),
    path('admin/', admin_site.urls),
    path('home/', home, name='home'),
    path('expedition/', include('ExpeditionApp.urls')),
    path('vehicules/', include('VehiculeApp.urls')),
    path('offres/', include('OffreApp.urls')),
    path('entreprises/', include('EntrepriseApp.urls')),
    path('comptes/inscription/', InscriptionView.as_view(), name='inscription'),
    path('comptes/', include('django.contrib.auth.urls')),
    path("api/", include(router.urls)),
    #login
    path('api-auth/', include('rest_framework.urls')),
    #formulaire d'authentification genere le token d'authentification
    #path('api/auth/token/', obtain_auth_token) il faut voir plus en detail obtain,
    path('api/auth/token/refresh/', TokenRefreshView.as_view(),name='token_refresh'),
    path('api/auth/token/verify/', TokenVerifyView.as_view(),name='token_verify'),
    path('api/token/', TokenObtainPairView.as_view(),name='token_obtain_pair'),
]