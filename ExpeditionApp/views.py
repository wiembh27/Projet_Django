from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from EntrepriseApp.mixins import ChargeurRequisMixin
from .models import Expedition
from .forms import ExpeditionForm
from OffreApp.models import Offre


def home(request):
    return HttpResponse("<h1>Welcome to Expeditions</h1>")


def welcome(request, name):
    return HttpResponse(f"Hello {name}")


def listExpeditions(request):
    expeditions = (
        Expedition.objects
        .filter(statut='publiee')
        .select_related('entreprise')
        .order_by('-created_at')
    )

    return render(
        request,
        'expedition/list.html',
        {'expeditions': expeditions, 'liste': expeditions}
    )


def detailsExpedition(request, pk):
    expedition = get_object_or_404(
        Expedition.objects.select_related('entreprise'),
        pk=pk
    )

    offres = (
        Offre.objects
        .filter(expedition=expedition)
        .select_related('transporteur', 'vehicule')
        .order_by('-date_proposition')
    )

    return render(
        request,
        'expedition/details.html',
        {
            'expedition': expedition,
            'exp': expedition,
            'offres': offres
        }
    )


def detail_expedition_reference(request, reference):
    expedition = get_object_or_404(
        Expedition,
        reference=reference
    )

    return detailsExpedition(request, expedition.pk)


class ExpeditionCreateView(ChargeurRequisMixin, CreateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form.html'
    success_url = reverse_lazy('expedition:liste')

    def form_valid(self, form):
        form.instance.entreprise = self.request.user.entreprise
        return super().form_valid(form)


class ExpeditionsDeMonEntrepriseMixin:
    def get_queryset(self):
        return Expedition.objects.filter(
            entreprise=self.request.user.entreprise
        )


class ExpeditionUpdateView(ChargeurRequisMixin,
                           ExpeditionsDeMonEntrepriseMixin,
                           UpdateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form.html'
    slug_field = 'reference'
    slug_url_kwarg = 'reference'
    success_url = reverse_lazy('expedition:liste')


class ExpeditionDeleteView(ChargeurRequisMixin,
                           ExpeditionsDeMonEntrepriseMixin,
                           DeleteView):
    model = Expedition
    template_name = 'expedition/confirm_delete.html'
    slug_field = 'reference'
    slug_url_kwarg = 'reference'
    success_url = reverse_lazy('expedition:liste')