from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from EntrepriseApp.mixins import TransporteurRequisMixin
from ExpeditionApp.models import Expedition
from VehiculeApp.models import Vehicule
from .models import Offre


def liste_offres(request):
    offres = (
        Offre.objects
        .select_related(
            'expedition',
            'transporteur',
            'vehicule'
        )
        .order_by('-date_proposition')
    )

    return render(
        request,
        'offre/liste.html',
        {'offres': offres}
    )


def detail_offre(request, pk):
    offre = get_object_or_404(
        Offre.objects.select_related(
            'expedition',
            'transporteur',
            'vehicule'
        ),
        pk=pk
    )

    return render(
        request,
        'offre/detail.html',
        {'offre': offre}
    )


class OffreCreateView(TransporteurRequisMixin, CreateView):
    model = Offre
    fields = ['expedition', 'vehicule', 'prix', 'delai_jours']
    template_name = 'offre/form.html'

    def get_entreprise_courante(self):
        return self.request.user.entreprise

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        entreprise = self.get_entreprise_courante()

        form.instance.transporteur = entreprise

        form.fields['vehicule'].queryset = Vehicule.objects.filter(
            entreprise=entreprise,
            disponibilite=True
        )

        form.fields['expedition'].queryset = Expedition.objects.filter(
            statut='publiee'
        )

        return form

    def form_valid(self, form):
        form.instance.transporteur = self.get_entreprise_courante()

        try:
            return super().form_valid(form)
        except ValidationError as e:
            form.add_error(None, e)
            return self.form_invalid(form)

    def get_success_url(self):
        return reverse('offres:detail', kwargs={'pk': self.object.pk})


class OffresDeMonEntrepriseMixin:
    def get_queryset(self):
        return Offre.objects.filter(
            transporteur=self.request.user.entreprise
        )


class OffreUpdateView(TransporteurRequisMixin,
                      OffresDeMonEntrepriseMixin,
                      UpdateView):
    model = Offre
    fields = ['vehicule', 'prix', 'delai_jours']
    template_name = 'offre/form.html'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields['vehicule'].queryset = Vehicule.objects.filter(
            entreprise=self.request.user.entreprise,
            disponibilite=True
        )

        return form

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ValidationError as e:
            form.add_error(None, e)
            return self.form_invalid(form)

    def get_success_url(self):
        return reverse('offres:detail', kwargs={'pk': self.object.pk})


class OffreDeleteView(TransporteurRequisMixin,
                      OffresDeMonEntrepriseMixin,
                      DeleteView):
    model = Offre
    template_name = 'offre/confirm_delete.html'
    success_url = reverse_lazy('offres:liste')