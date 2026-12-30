#include "doubleh.h"
#include <array>
#include <string>

struct Pocket {
    int target;
    int root;
    std::array<double, 5> center;
};

int main(int argc, char** argv) {
    assert(fegetround() == FE_TONEAREST);
    const bool negative = argc == 2 && std::string(argv[1]) == "--negative";
    if (argc != 1 && !negative) return 2;

    // Each coordinate is expanded by 2e-8, enclosing the rounded log
    // endpoints and the second reported failed box in the given root.
    const Pocket pockets[] = {
        {2052, 62, {.48730468725, .30901673595, .090507050755, -.004790430824, 0}},
        {2052, 63, {.49218750025, .31335237185, .092003017955, -.001262224494, 0}},
        {2055, 61, {.482737242, .306994661, .085540581, -.0225607053, 0}},
        {2055, 62, {.48437500025, .308161144, .083533745, -.0112330285, 0}},
        {2055, 63, {.49218750025, .313635936, .091717773, -.0174128885, 0}},
        {2055, 64, {.50000000025, .323018744, .093187586, -.012117711, 0}},
        {2055, 65, {.50781250025, .330668628, .093475741, -.002294569, 0}},
        {2055, 66, {.51562500025, .343025548, .094383002, -.001571122, 0}},
    };
    for (const Pocket& pocket : pockets) {
        if (negative && (pocket.target != 2055 || pocket.root != 62)) continue;
        target = pocket.target;
        Box box;
        for (int i = 0; i < 4; ++i)
            box.X[i] = I(pocket.center[i]) + I(-2e-8, 2e-8);
        box.X[4] = I(0, up(2e-8));

        Tdata right;
        if (!right.set(box)) {
            std::cerr << "Unexpected infeasible pocket input\n";
            return 2;
        }
        Tdata left = right.flip();
        if (negative) {
            if (!single_gate::section(right, left)) return 2;
            double_horizontal::Side R(right, 3), L(left, 3);
            // Inflate the ceiling through C=(0,H); the proposed
            // quadrant contains the actual upper endpoint.
            const bool clear = L.quadrantClear(R, 0., left.H.h);
            cout << "endpoint-containing quadrant: " << (clear ? "CLEAR" : "FAIL") << endl;
            return clear ? 0 : 1;
        }

        const bool clear = double_horizontal::test(right, left, 3);
        cout << pocket.target << "/1000 root " << pocket.root
             << ": " << (clear ? "CLEAR" : "FAIL") << endl;
        if (!clear) return 1;
    }
    return 0;
}
