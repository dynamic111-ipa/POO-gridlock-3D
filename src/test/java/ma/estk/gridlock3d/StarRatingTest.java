package ma.estk.gridlock3d;

import ma.estk.gridlock3d.model.StarRating;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class StarRatingTest {

    @Test
    void computesThreeTwoOrOneStarAccordingToThresholds() {
        assertEquals(3, StarRating.computeStars(0L, 25, 50));
        assertEquals(3, StarRating.computeStars(25_000L, 25, 50));
        assertEquals(2, StarRating.computeStars(25_001L, 25, 50));
        assertEquals(2, StarRating.computeStars(50_000L, 25, 50));
        assertEquals(1, StarRating.computeStars(50_001L, 25, 50));
        assertEquals(1, StarRating.computeStars(120_000L, 25, 50));
    }
}
