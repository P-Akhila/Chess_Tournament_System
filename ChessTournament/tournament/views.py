from django.shortcuts import render, redirect
from .forms import PlayerForm,TournamentForm


def dashboard(request):
    return render(request, 'dashboard.html')


def add_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('player_list')   # We'll create this page next
    else:
        form = PlayerForm()

    return render(request, 'player_form.html', {'form': form})


from .models import Player, Match


def player_list(request):
    players = Player.objects.all()
    return render(request, 'player_list.html', {'players': players})

from django.shortcuts import get_object_or_404

def edit_player(request, id):
    player = get_object_or_404(Player, id=id)

    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = PlayerForm(instance=player)

    return render(request, 'player_form.html', {'form': form})


def delete_player(request, id):
    player = get_object_or_404(Player, id=id)
    player.delete()
    return redirect('player_list')


def add_tournament(request):
    if request.method == 'POST':
        form = TournamentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('tournament_list')

    else:
        form = TournamentForm()

    return render(request, 'tournament_form.html', {'form': form})


from .models import Tournament

def tournament_list(request):
    tournaments = Tournament.objects.all()
    return render(request, 'tournament_list.html', {'tournaments': tournaments})


def edit_tournament(request, id):
    tournament = get_object_or_404(Tournament, id=id)

    if request.method == 'POST':
        form = TournamentForm(request.POST, instance=tournament)

        if form.is_valid():
            form.save()
            return redirect('tournament_list')

    else:
        form = TournamentForm(instance=tournament)

    return render(request, 'tournament_form.html', {'form': form})


def delete_tournament(request, id):
    tournament = get_object_or_404(Tournament, id=id)
    tournament.delete()
    return redirect('tournament_list')

import random
from django.http import HttpResponse
def generate_matches(request, id):

    tournament = get_object_or_404(Tournament, id=id)
    Match.objects.filter(tournament=tournament).delete()

    players = list(tournament.players.all())
    print("Total Players:", len(players))
    random.shuffle(players)
    for i in range(0, len(players), 2):

        if i + 1 < len(players):
            player1 = players[i]
            player2 = players[i + 1]

            winner = random.choice([player1, player2])

            Match.objects.create(
                tournament=tournament,
                player1=player1,
                player2=player2,
                winner=winner)

    return redirect('match_list')

def match_list(request):
    matches = Match.objects.all()
    return render(request, 'match_list.html', {'matches': matches})

from django.db.models import Count

def rankings(request):
    rankings = (
        Player.objects
        .annotate(total_wins=Count('winner'))
        .order_by('-total_wins')
    )

    return render(request, 'rankings.html', {
        'rankings': rankings
    })