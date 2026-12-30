from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    DetailView,
    UpdateView,
    CreateView,
    ListView,
    DeleteView,
)
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

from .models import Provider


class ProviderCreateView(LoginRequiredMixin, CreateView):
    model = Provider
    template_name = "create-services-provider.html"
    fields = [
        "specialization",
        "bio",
        "experience_years",
    ]

    def dispatch(self, request, *args, **kwargs):
        if request.user.role != "provider":
            raise PermissionDenied

        if hasattr(request.user, "provider_profile"):
            return redirect(
                "providers:detail",
                pk=request.user.provider_profile.pk
            )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.provider = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "providers:detail",
            kwargs={"pk": self.object.pk}
        )

class ProviderListView(LoginRequiredMixin, ListView):
    model = Provider
    template_name = "list-services-provider.html"
    context_object_name = "providers"

    def get_queryset(self):
        print("LOGGED USER:", self.request.user)
        print("USER ID:", self.request.user.pk)
        print("ROLE:", self.request.user.role)

        queryset = Provider.objects.filter(
            provider=self.request.user
        )

        print("PROVIDERS:", queryset)

        return queryset


class ProviderDetailView(LoginRequiredMixin, DetailView):
    model = Provider
    template_name = "detail-services-provider.html"
    context_object_name = "provider"

    def get_queryset(self):
        return Provider.objects.filter(
            provider=self.request.user
        )


class ProviderUpdateView(LoginRequiredMixin, UpdateView):
    model = Provider
    template_name = "update-services-provider.html"
    fields = [
        "specialization",
        "bio",
        "experience_years",
    ]
    success_url = reverse_lazy("providers:list")

    def get_queryset(self):
        return Provider.objects.filter(
            provider=self.request.user
        )


class ProviderDeleteView(LoginRequiredMixin, DeleteView):
    model = Provider
    template_name = "delete-services-provider.html"
    success_url = reverse_lazy("providers:list")

    def get_queryset(self):
        return Provider.objects.filter(
            provider=self.request.user
        )