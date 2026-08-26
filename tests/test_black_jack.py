import pytest

from conftest import load_script

black_jack = load_script("black_jack.py")


def test_card_str_uses_rank_and_suit():
    card = black_jack.Card("Hearts", "Ace")
    assert str(card) == "Ace of Hearts"


def test_deck_contains_every_rank_and_suit_combination():
    deck = black_jack.Deck()

    assert len(deck.deck) == 52
    assert len({(card.suit, card.rank) for card in deck.deck}) == 52


def test_deck_str_lists_all_cards():
    deck = black_jack.Deck()

    text = str(deck)

    assert text.startswith("The deck has:")
    assert text.count("\n") == 52


def test_shuffle_keeps_the_same_cards_in_a_different_order():
    deck = black_jack.Deck()
    before = list(deck.deck)

    deck.shuffle()

    assert sorted(map(str, deck.deck)) == sorted(map(str, before))
    assert [str(card) for card in deck.deck] != [str(card) for card in before]


def test_deal_removes_and_returns_the_top_card():
    deck = black_jack.Deck()
    expected = deck.deck[-1]

    card = deck.deal()

    assert card is expected
    assert len(deck.deck) == 51


@pytest.mark.parametrize(
    "ranks, expected",
    [(["Two", "Three"], 5), (["King", "Ace"], 21), (["Ten", "Jack", "Queen"], 30)],
)
def test_hand_add_card_accumulates_values(ranks, expected):
    hand = black_jack.Hand()

    for rank in ranks:
        hand.add_card(black_jack.Card("Spades", rank))

    assert hand.value == expected
    assert len(hand.cards) == len(ranks)


def test_hand_tracks_the_number_of_aces():
    hand = black_jack.Hand()

    hand.add_card(black_jack.Card("Spades", "Ace"))
    hand.add_card(black_jack.Card("Hearts", "Ace"))

    assert hand.aces == 2


def test_adjust_for_ace_downgrades_aces_while_busted():
    hand = black_jack.Hand()
    for rank in ("Ace", "Ace", "Nine"):
        hand.add_card(black_jack.Card("Clubs", rank))
    assert hand.value == 31

    hand.adjust_for_ace()

    assert hand.value == 21
    assert hand.aces == 1


def test_adjust_for_ace_is_a_no_op_below_21():
    hand = black_jack.Hand()
    hand.add_card(black_jack.Card("Clubs", "Ace"))

    hand.adjust_for_ace()

    assert hand.value == 11
    assert hand.aces == 1


def test_chips_win_and_lose_bet():
    chips = black_jack.Chips()
    chips.bet = 30

    chips.win_bet()
    assert chips.total == 130

    chips.lose_bet()
    assert chips.total == 100


def test_hit_deals_a_card_and_adjusts_for_aces():
    deck = black_jack.Deck()
    hand = black_jack.Hand()

    black_jack.hit(deck, hand)

    assert len(hand.cards) == 1
    assert len(deck.deck) == 51
    assert hand.value == black_jack.values[hand.cards[0].rank]


def test_take_bet_rejects_non_integers_and_bets_above_the_total(monkeypatch, capsys):
    chips = black_jack.Chips()
    answers = iter(["abc", "500", "40"])
    monkeypatch.setattr("builtins.input", lambda *_: next(answers))

    black_jack.take_bet(chips)

    out = capsys.readouterr().out
    assert "a bet must be an integer" in out
    assert "your bet can't exceed" in out
    assert chips.bet == 40


def test_hit_or_stand_hits_then_stands(monkeypatch):
    deck = black_jack.Deck()
    hand = black_jack.Hand()
    answers = iter(["h", "s"])
    monkeypatch.setattr("builtins.input", lambda *_: next(answers))
    monkeypatch.setattr(black_jack, "playing", True)

    black_jack.hit_or_stand(deck, hand)
    assert len(hand.cards) == 1

    black_jack.hit_or_stand(deck, hand)
    assert len(hand.cards) == 1
    assert black_jack.playing is False


def test_outcome_helpers_update_the_chips():
    chips = black_jack.Chips()
    chips.bet = 20
    player, dealer = black_jack.Hand(), black_jack.Hand()

    black_jack.player_wins(player, dealer, chips)
    black_jack.dealer_busts(player, dealer, chips)
    assert chips.total == 140

    black_jack.player_busts(player, dealer, chips)
    black_jack.dealer_wins(player, dealer, chips)
    assert chips.total == 100
