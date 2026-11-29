// Exhaustive deduplication of all cyclic block-reflection encodings at N=42.
// This is an independent finite check of the closed-form count in the theory note.
#include <array>
#include <cstdint>
#include <cstdio>
#include <unordered_set>

struct Key {
    std::array<std::uint64_t, 4> words{}; // 42 six-bit partners = 252 bits
    bool operator==(Key const& other) const noexcept { return words == other.words; }
};

struct KeyHash {
    std::size_t operator()(Key const& key) const noexcept {
        std::uint64_t h = 0x9e3779b97f4a7c15ULL;
        for (std::uint64_t x : key.words) {
            x ^= x >> 30;
            x *= 0xbf58476d1ce4e5b9ULL;
            x ^= x >> 27;
            x *= 0x94d049bb133111ebULL;
            x ^= x >> 31;
            h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
        }
        return static_cast<std::size_t>(h);
    }
};

static Key encode(const std::array<int, 42>& partner) {
    Key key{};
    for (int vertex = 0; vertex < 42; ++vertex) {
        const std::uint64_t value = static_cast<std::uint64_t>(partner[vertex]);
        const int bit = 6 * vertex;
        const int word = bit / 64;
        const int offset = bit % 64;
        key.words[word] |= value << offset;
        if (offset > 58) key.words[word + 1] |= value >> (64 - offset);
    }
    return key;
}

int main() {
    constexpr int N = 42;
    constexpr int n = 21;
    constexpr std::uint32_t masks = 1u << (n - 1);
    std::unordered_set<Key, KeyHash> unique;
    unique.reserve(4'300'000);
    std::array<int, N> partner{};

    for (int cut = 0; cut < N; ++cut) {
        for (std::uint32_t mask = 0; mask < masks; ++mask) {
            int start_half_units = 0;
            for (int gap = 0; gap < n - 1; ++gap) {
                if ((mask & (1u << gap)) == 0) continue;
                const int length = 2 * (gap + 1 - start_half_units);
                for (int j = 0; j < length / 2; ++j) {
                    const int left = (cut + 1 + 2 * start_half_units + j) % N;
                    const int right = (cut + 1 + 2 * start_half_units + length - 1 - j) % N;
                    partner[left] = right;
                    partner[right] = left;
                }
                start_half_units = gap + 1;
            }
            const int length = 2 * (n - start_half_units);
            for (int j = 0; j < length / 2; ++j) {
                const int left = (cut + 1 + 2 * start_half_units + j) % N;
                const int right = (cut + 1 + 2 * start_half_units + length - 1 - j) % N;
                partner[left] = right;
                partner[right] = left;
            }
            unique.insert(encode(partner));
        }
    }

    constexpr std::uint64_t expected = 4'193'861;
    if (unique.size() != expected) {
        std::fprintf(stderr, "count mismatch: got %zu, expected %llu\n",
                     unique.size(), static_cast<unsigned long long>(expected));
        return 1;
    }
    std::printf("N=42 unique_proper_block_reflection_matchings=%zu\n", unique.size());
    std::printf("raw_cut_composition_encodings=%llu\n",
                static_cast<unsigned long long>(N) * masks);
    return 0;
}
