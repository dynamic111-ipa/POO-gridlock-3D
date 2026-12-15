package ma.estk.gridlock3d.model;

/**
 * Calcul du nombre d'étoiles (1 à 3) selon le temps écoulé (règle R6).
 * ★★★ si temps ≤ T3 ; ★★ si temps ≤ T2 ; sinon ★.
 */
public final class StarRating {

    private StarRating() {}

    /**
     * Calcule les étoiles obtenues pour une durée en millisecondes.
     */
    public static int computeStars(long elapsedMs, int star3Sec, int star2Sec) {
        long clampedMs = Math.max(0L, elapsedMs);
        if (clampedMs <= star3Sec * 1000L) {
            return 3;
        }
        if (clampedMs <= star2Sec * 1000L) {
            return 2;
        }
        return 1;
    }

    /**
     * Surcharge pratique pour un niveau donné.
     */
    public static int computeStars(long elapsedMs, Level level) {
        return computeStars(elapsedMs, level.getStar3Sec(), level.getStar2Sec());
    }
}
