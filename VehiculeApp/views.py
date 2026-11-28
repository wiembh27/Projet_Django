from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from EntrepriseApp.mixins import TransporteurRequisMixin
from .models import Vehicule
from .forms import VehiculeForm
from OffreApp.models import Offre


def liste_vehicules(request):
    vehicules = (
        Vehicule.objects
        .select_related('entreprise')
        .order_by('-created_at')
    )

    return render(
        request,
        'vehicule/liste.html',
        {'vehicules': vehicules}
    )


def detail_vehicule(request, pk):
    vehicule = get_object_or_404(
        Vehicule.objects.select_related('entreprise'),
        pk=pk
    )

    return render(
        request,
        'vehicule/detail.html',
        {'vehicule': vehicule}
    )


class VehiculeCreateView(TransporteurRequisMixin, CreateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form.html'
    success_url = reverse_lazy('vehicules:liste')

    def form_valid(self, form):
        form.instance.entreprise = self.request.user.entreprise
        return super().form_valid(form)


class VehiculesDeMonEntrepriseMixin:
    def get_queryset(self):
        return Vehicule.objects.filter(
            entreprise=self.request.user.entreprise
        )


class VehiculeUpdateView(TransporteurRequisMixin,
                        VehiculesDeMonEntrepriseMixin,
                        UpdateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form.html'
    success_url = reverse_lazy('vehicules:liste')


class VehiculeDeleteView(TransporteurRequisMixin,
                        VehiculesDeMonEntrepriseMixin,
                        DeleteView):
    model = Vehicule
    template_name = 'vehicule/confirm_delete.html'
    success_url = reverse_lazy('vehicules:liste')

    def form_valid(self, form):
        if Offre.objects.filter(vehicule=self.object).exists():
            messages.error(
                self.request,
                "Impossible de supprimer ce véhicule : "
                "des offres lui sont associées."
            )
            return redirect('vehicules:detail', pk=self.object.pk)

        return super().form_valid(form)


from django.views.generic import ListView


class MesVehiculesView(TransporteurRequisMixin,
                       VehiculesDeMonEntrepriseMixin,
                       ListView):
    model = Vehicule
    template_name = 'vehicule/liste.html'
    context_object_name = 'vehicules'