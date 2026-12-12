import { useState } from "react";
import { createFileRoute } from "@tanstack/react-router";
import harga1 from "@/assets/ggs-harga-promo-beauty-revisi-1-nail.png.asset.json";
import harga2 from "@/assets/ggs-harga-promo-bersama-2-hair.png.asset.json";
import harga3 from "@/assets/ggs-harga-promo-bersama-3-colour.png.asset.json";
import harga4 from "@/assets/ggs-harga-promo-beauty-ketombe-4-treatment.png.asset.json";
import harga5 from "@/assets/ggs-harga-promo-bersama-5-massage.png.asset.json";
import harga6 from "@/assets/ggs-harga-promo-bersama-6-body.png.asset.json";
import harga7 from "@/assets/ggs-harga-promo-beauty-revisi-7-paket-anak.png.asset.json";
import hargaCowok1 from "@/assets/ggs-harga-promo-cowok-1-hair-cut-20.png.asset.json";
import hargaCowok2 from "@/assets/ggs-harga-promo-cowok-2-paket-20.png.asset.json";
import beauty from "@/assets/ggs-feed-81-libur-tengah.png.asset.json";
import beautyBaru from "@/assets/ggs-beauty-libur-footer-polos.png.asset.json";
import promo from "@/assets/ggs-promo-weekend-beauty-50-barber-potong-20.png.asset.json";
import syarat from "@/assets/ggs-promo-weekend-syarat-reservasi-15.png.asset.json";
import reminder from "@/assets/ggs-reminder-promo-minggu-13-desember.png.asset.json";
import story from "@/assets/ggs-story-reservasi-nail-menyatu-halus.png.asset.json";
import kolab from "@/assets/ggs-beauty-cowok-libur-kolaborasi.png.asset.json";
import cowok from "@/assets/ggs-cowok-libur-latar-foto.png.asset.json";
import dokumentasi from "@/assets/ggs-beauty-dokumentasi-lembut.png.asset.json";
import majalah1 from "@/assets/ggs-beauty-majalah-lembut-01-nail.png.asset.json";
import majalah2 from "@/assets/ggs-beauty-majalah-lembut-02-hair.png.asset.json";
import majalah3 from "@/assets/ggs-beauty-majalah-lembut-03-pedicure-massage.png.asset.json";
import majalah4 from "@/assets/ggs-beauty-majalah-lembut-04-suasana-salon.png.asset.json";
import nailArt1 from "@/assets/ggs-beauty-nail-art-tajam-01.png.asset.json";
import nailArt2 from "@/assets/ggs-beauty-nail-art-tajam-02.png.asset.json";
import nailArt3 from "@/assets/ggs-beauty-nail-art-tajam-03.png.asset.json";
import nailArt4 from "@/assets/ggs-beauty-nail-art-jam-buka-samping-04.png.asset.json";
import videoMajalah from "@/assets/ggs-beauty-hari-ini-grid.mp4.asset.json";
import contactCenter from "@/assets/ggs-contact-center-beauty-barber.png.asset.json";
import { PakemCowok } from "@/components/pakem-cowok";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "GGS — Poster Promo & Libur" },
      { name: "description", content: "Poster libur GGS Beauty dan GGS Cowok, buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:title", content: "GGS — Poster Promo & Libur" },
      { property: "og:description", content: "Buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

type Poster = { label: string; src: string; file: string; alt: string; height?: number; video?: { poster: string } };

const PROMO: Poster[] = [
  { label: "Reminder Minggu", src: reminder.url, file: "ggs-reminder-promo-minggu-13-desember-HD.png", alt: "GGS Beauty dan GGS Barber, reminder promo weekend: besok Minggu, 13 Desember 2026, wajib reservasi, reservasi hari ini untuk treatment besok. Sudah reservasi promo berlaku, tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
  { label: "Story Reservasi", src: story.url, file: "ggs-story-reservasi-minggu-13-HD.png", height: 3840, alt: "Story 9:16 GGS Beauty dan GGS Barber: jangan lupa reservasi buat besok ya, Minggu 13 Desember 2026, karena untuk dapatkan promo harus reservasi. Sudah reservasi promo berlaku, tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
  { label: "Poster Promo", src: promo.url, file: "ggs-promo-weekend-diskon-50-HD.png", alt: "GGS Beauty dan GGS Barber: spesial weekend Sabtu & Minggu, Beauty all treatment diskon 50%, Barber potong rambut diskon 20% dan lainnya 50%, dari harga normal, 12 – 13 Desember 2026, booking sebelum penuh" },
  { label: "Syarat Promo", src: syarat.url, file: "ggs-promo-weekend-syarat-booking-h1-HD.png", alt: "GGS Beauty dan GGS Barber, syarat promo weekend 12 – 13 Desember 2026: wajib booking H-1, sehari sebelum treatment. Sudah booking H-1 promo berlaku, datang tanpa reservasi hanya diskon 15% dengan ketentuan dari admin" },
];

const HARGA_BEAUTY: Poster[] = [
  { label: "Nail", src: harga1.url, file: "ggs-beauty-harga-promo-1-nail-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Nail: harga normal dicoret dan harga diskon 50%, kuku asli polos dan kuku asli kaki 35.000, motif dan tambah aksesoris tidak diskon" },
  { label: "Hair", src: harga2.url, file: "ggs-beauty-harga-promo-2-hair-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Hair: harga normal dicoret dan harga diskon 50%" },
  { label: "Colour", src: harga3.url, file: "ggs-beauty-harga-promo-3-colour-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Colour: harga normal dicoret dan harga diskon 50%" },
  { label: "Treatment", src: harga4.url, file: "ggs-beauty-harga-promo-4-treatment-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Treatment: harga normal dicoret dan harga diskon 50%, masker ketombe 150.000 jadi 75.000, treatment ketombe 250.000 jadi 125.000, treatment kutu anak + catok 100.000 dan dewasa + catok 135.000" },
  { label: "Massage", src: harga5.url, file: "ggs-beauty-harga-promo-5-massage-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Massage: harga normal dicoret dan harga diskon 50%" },
  { label: "Body", src: harga6.url, file: "ggs-beauty-harga-promo-6-body-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Body: harga normal dicoret dan harga diskon 50%" },
  { label: "Paket & Anak", src: harga7.url, file: "ggs-beauty-harga-promo-7-paket-anak-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Paket & Anak: Bundling Package harga normal (tidak termasuk promo), Khusus Treatment Anak diskon 50%" },
];

const HARGA_COWOK: Poster[] = [
  { label: "Hair Cut & Addition", src: hargaCowok1.url, file: "ggs-cowok-harga-promo-1-hair-cut-addition-HD.png", alt: "GGS Barber harga promo weekend 12 – 13 Desember 2026, Hair Cut diskon 20% dan Addition diskon 50%, harga normal dicoret" },
  { label: "Styling & Paket", src: hargaCowok2.url, file: "ggs-cowok-harga-promo-2-styling-paket-HD.png", alt: "GGS Barber harga promo weekend 12 – 13 Desember 2026, Hair Styling diskon 50% dan Paket Ekonomis diskon 20%, harga normal dicoret" },
];

const LIBUR: Poster[] = [
  { label: "Cewek: Bingkai Kepang", src: beauty.url, file: "ggs-beauty-libur-hari-ini-HD.png", alt: "GGS Beauty: Hari Ini Libur dalam bingkai kepang pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Cewek: Identitas Baru", src: beautyBaru.url, file: "ggs-beauty-libur-identitas-HD.png", alt: "GGS Beauty Salon & Spa: Hari Ini Libur dengan header dan footer pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Bersama", src: kolab.url, file: "ggs-beauty-cowok-libur-kolaborasi-HD.png", alt: "Poster kolaborasi GGS Beauty dan GGS Barber: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "Cowok", src: cowok.url, file: "ggs-cowok-libur-hari-ini-HD.png", alt: "GGS Barber Hairstudio: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
];

const CEWEK_TERBARU: Poster[] = [
  { label: "Nail Art 1", src: nailArt1.url, file: "ggs-beauty-nail-art-01-HD.png", alt: "GGS Beauty Nail Art slide 1: dua tangan dengan kuku cokelat metalik di atas nampan Beauty, foto penuh sampai tepi, logo bulat HD dan tulisan Beauty dengan garis tepi putih, pita footer asli" },
  { label: "Nail Art 2", src: nailArt2.url, file: "ggs-beauty-nail-art-02-HD.png", alt: "GGS Beauty Nail Art slide 2: tangan memegang nampan GGS Studio Beauty dengan serpihan emas, foto penuh sampai tepi, logo bulat HD dan tulisan Beauty dengan garis tepi putih, pita footer asli" },
  { label: "Nail Art 3", src: nailArt3.url, file: "ggs-beauty-nail-art-03-HD.png", alt: "GGS Beauty Nail Art slide 3: dua tangan dengan kuku cokelat metalik di atas nampan GGS Studio Beauty, foto penuh sampai tepi, logo bulat HD dan tulisan Beauty dengan garis tepi putih, pita footer asli" },
  { label: "Nail Art 4", src: nailArt4.url, file: "ggs-beauty-nail-art-04-HD.png", alt: "GGS Beauty Nail Art slide 4: dua tangan dengan kuku pink metalik berkilau di atas nampan Beauty, foto penuh sampai tepi, tulisan We are open 09.00–21.00 di ruang kosong sebelah kiri tangan, logo bulat HD dan tulisan Beauty dengan garis tepi putih, pita footer asli" },
  { label: "Video Grid", src: videoMajalah.url, file: "ggs-beauty-hari-ini-grid.mp4", alt: "Video Hari Ini di GGS Beauty gaya grid: halaman Nail, Hair, Pedicure & Massage dan Suasana Salon berisi beberapa foto, bergeser seperti carousel dan berulang, dengan header dan footer GGS Beauty", video: { poster: dokumentasi.url } },
  { label: "Majalah 1: Nail", src: majalah1.url, file: "ggs-beauty-majalah-1-nail-HD.png", alt: "GGS Beauty gaya majalah, halaman 01 Nail: tiga foto dokumentasi layanan nail di salon, dengan header dan footer GGS Beauty" },
  { label: "Majalah 2: Hair", src: majalah2.url, file: "ggs-beauty-majalah-2-hair-HD.png", alt: "GGS Beauty gaya majalah, halaman 02 Hair: foto dokumentasi hair treatment dan hair styling, dengan header dan footer GGS Beauty" },
  { label: "Majalah 3: Pedicure & Massage", src: majalah3.url, file: "ggs-beauty-majalah-3-pedicure-massage-HD.png", alt: "GGS Beauty gaya majalah, halaman 03 Pedicure & Massage: foto dokumentasi pedicure dan massage, dengan header dan footer GGS Beauty" },
  { label: "Majalah 4: Suasana Salon", src: majalah4.url, file: "ggs-beauty-majalah-4-suasana-salon-HD.png", alt: "GGS Beauty gaya majalah, halaman 04 Suasana Salon: foto ruang tunggu dan meja nail, dengan header dan footer GGS Beauty" },
  { label: "Dokumentasi Hari Ini", src: dokumentasi.url, file: "ggs-beauty-dokumentasi-hari-ini-HD.png", alt: "Hari Ini di GGS Beauty, Sabtu, 12 Desember 2026: header dan footer GGS Beauty dengan enam foto dokumentasi salon tanpa bingkai, nail, hair treatment, hair styling, pedicure, massage, dan ruang tunggu" },
];

const CONTACT: Poster[] = [
  { label: "Contact Center", src: contactCenter.url, file: "ggs-contact-center-beauty-barber-HD.png", alt: "Contact Center GGS Beauty dan GGS Barber: kode QR WhatsApp, GGS Beauty WA 0823-4277-7723 Instagram @ggsbeauty.hair.co, GGS Barber WA 0813-3335-9200 Instagram @hairstudio.ggs.grt" },
];

const GROUPS = [
  { label: "Promo Bersama", posters: PROMO },
  { label: "Harga Beauty", posters: HARGA_BEAUTY },
  { label: "Harga Cowok", posters: HARGA_COWOK },
  { label: "Hari Ini Libur", posters: LIBUR },
  { label: "Pakem Cowok", posters: [] },
  { label: "Cewek Terbaru", posters: CEWEK_TERBARU },
  { label: "Contact Center", posters: CONTACT },
];

async function download(src: string, file: string) {
  // Inside the editor preview (an iframe) browsers often block downloads: open the HD file in a new tab instead.
  if (window.self !== window.top) {
    window.open(src, "_blank", "noopener");
    return;
  }
  try {
    const res = await fetch(src);
    if (!res.ok) throw new Error(String(res.status));
    const url = URL.createObjectURL(await res.blob());
    const a = document.createElement("a");
    a.href = url;
    a.download = file;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch {
    window.open(src, "_blank", "noopener");
  }
}

const selectClass =
  "w-full appearance-none rounded-xl border border-rose/25 bg-paper bg-[url('data:image/svg+xml;charset=utf-8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 12 8%22%3E%3Cpath d=%22M1 1l5 5 5-5%22 fill=%22none%22 stroke=%22%23b4536b%22 stroke-width=%221.6%22 stroke-linecap=%22round%22/%3E%3C/svg%3E')] bg-[length:12px] bg-[right_14px_center] bg-no-repeat py-2.5 pl-4 pr-10 text-sm font-semibold text-ink shadow-sm outline-none transition focus:border-rose";

function Index() {
  const [group, setGroup] = useState(0);
  const [slide, setSlide] = useState(0);
  const posters = GROUPS[group]?.posters ?? PROMO;
  const p = posters[slide] ?? posters[0];
  const isPakem = group === 4;
  const groupVideo = posters.find((x) => x.video);
  if (!p && !isPakem) return null;
  return (
    <main className="flex min-h-screen flex-col items-center gap-4 bg-background p-4 py-6">
      <div className="flex w-full max-w-[540px] flex-col gap-2 sm:flex-row">
        <label className="flex-1">
          <span className="mb-1 block text-[11px] font-semibold uppercase tracking-wide text-ink/50">Jenis poster</span>
          <select
            aria-label="Jenis poster"
            value={group}
            onChange={(e) => { setGroup(Number(e.target.value)); setSlide(0); }}
            className={selectClass}
          >
            {GROUPS.map((g, i) => (
              <option key={g.label} value={i}>{g.label}</option>
            ))}
          </select>
        </label>
        {!isPakem && <label className="flex-1">
          <span className="mb-1 block text-[11px] font-semibold uppercase tracking-wide text-ink/50">Slide</span>
          <select
            aria-label="Slide"
            value={slide}
            onChange={(e) => setSlide(Number(e.target.value))}
            className={selectClass}
          >
            {posters.map((x, i) => (
              <option key={x.label} value={i}>{x.label}</option>
            ))}
          </select>
        </label>}
      </div>
      {isPakem ? <PakemCowok /> : p && <section className="flex w-full max-w-[540px] flex-col items-center gap-4">
        {p.video ? (
          <video key={p.src} src={p.src} poster={p.video.poster} aria-label={p.alt} controls loop playsInline preload="metadata" className="aspect-[3/4] w-full bg-paper shadow-poster" />
        ) : (
          <img key={p.src} src={p.src} alt={p.alt} width={2160} height={p.height ?? 2880} fetchPriority="high" className="h-auto w-full shadow-poster" />
        )}
        <button
          type="button"
          onClick={() => download(p.src, p.file)}
          className="rounded-full bg-rose px-7 py-3 font-semibold text-paper shadow-poster transition hover:opacity-90"
        >
          {p.video ? `Download ${p.label} (MP4)` : `Download PNG ${p.label} (2160 × ${p.height ?? 2880}, HD)`}
        </button>
        {groupVideo && !p.video && (
          <button
            type="button"
            onClick={() => download(groupVideo.src, groupVideo.file)}
            className="rounded-full border border-rose/40 bg-paper px-7 py-3 font-semibold text-rose shadow-sm transition hover:bg-rose/5"
          >
            Download {groupVideo.label} (MP4)
          </button>
        )}
      </section>}
    </main>
  );
}
