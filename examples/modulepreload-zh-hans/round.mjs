document.dispatchEvent(new Event("round-module-evaluated"));

let roundsPlayed = 0;

export function playRound() {
  roundsPlayed += 1;
  return roundsPlayed;
}
