import Foundation
import WidgetKit
import SwiftUI

// MARK: - Données partagées par l'app (App Group)

private let appGroup = "group.com.istiqama.quotidien"
private let summaryKey = "istiqama.summary"
private let prayerNames = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]

/// Bilan d'une journée, écrit par l'app (voir widgetSummary() dans app.js).
struct DaySummary: Codable {
    var date: String
    var prayers: [String: String]
    var prayerCount: Double
    var quranPages: Double
    var istighfar: Double
    var dhikr: Double
    var done: Double
    var total: Double

    static func empty(_ date: String) -> DaySummary {
        DaySummary(date: date, prayers: [:], prayerCount: 0, quranPages: 0, istighfar: 0, dhikr: 0, done: 0, total: 0)
    }

    var onTimeCount: Int { prayers.values.filter { $0 == "ontime" }.count }
}

struct Summary: Codable {
    var version: Int?
    var updatedAt: String?
    var quranPage: Double?
    var quranTotal: Double?
    var days: [DaySummary]
}

enum SummaryStore {
    static func load() -> Summary? {
        guard let json = UserDefaults(suiteName: appGroup)?.string(forKey: summaryKey),
              let data = json.data(using: .utf8) else { return nil }
        return try? JSONDecoder().decode(Summary.self, from: data)
    }
}

private func dayKey(_ date: Date) -> String {
    let c = Calendar.current.dateComponents([.year, .month, .day], from: date)
    return String(format: "%04ld-%02ld-%02ld", c.year ?? 0, c.month ?? 0, c.day ?? 0)
}

private func parseDayKey(_ key: String) -> Date? {
    let parts = key.split(separator: "-").compactMap { Int($0) }
    guard parts.count == 3 else { return nil }
    return Calendar.current.date(from: DateComponents(year: parts[0], month: parts[1], day: parts[2], hour: 12))
}

private let numberFormatter: NumberFormatter = {
    let f = NumberFormatter()
    f.locale = Locale(identifier: "fr_FR")
    f.numberStyle = .decimal
    f.maximumFractionDigits = 0
    return f
}()

private func fmt(_ value: Double) -> String {
    numberFormatter.string(from: NSNumber(value: value.rounded(.down))) ?? "\(Int(value))"
}

private let weekdayFormatter: DateFormatter = {
    let f = DateFormatter()
    f.locale = Locale(identifier: "fr_FR")
    f.dateFormat = "EEEEE"
    return f
}()

private func weekdayInitial(_ key: String) -> String {
    guard let d = parseDayKey(key) else { return "" }
    return weekdayFormatter.string(from: d).uppercased()
}

// MARK: - Timeline

struct BilanEntry: TimelineEntry {
    let date: Date
    let today: DaySummary
    /// Les 7 derniers jours, du plus ancien à aujourd'hui.
    let week: [DaySummary]
    let hasData: Bool

    var weekPrayers: Int { Int(week.reduce(0) { $0 + $1.prayerCount }) }
    var weekOnTime: Int { week.reduce(0) { $0 + $1.onTimeCount } }
    var weekQuran: Double { week.reduce(0) { $0 + $1.quranPages } }
    var weekIstighfar: Double { week.reduce(0) { $0 + $1.istighfar } }
    var weekDhikr: Double { week.reduce(0) { $0 + $1.dhikr } }

    static func make(at date: Date, summary: Summary?) -> BilanEntry {
        var byDate: [String: DaySummary] = [:]
        for day in summary?.days ?? [] { byDate[day.date] = day }
        var week: [DaySummary] = []
        for offset in -6...0 {
            let d = Calendar.current.date(byAdding: .day, value: offset, to: date) ?? date
            let key = dayKey(d)
            week.append(byDate[key] ?? .empty(key))
        }
        return BilanEntry(date: date, today: week.last ?? .empty(dayKey(date)), week: week, hasData: summary != nil)
    }

    /// Exemple affiché dans la galerie des widgets.
    static var sample: BilanEntry {
        let now = Date()
        var week: [DaySummary] = []
        let counts: [Double] = [5, 4, 5, 3, 5, 4, 3]
        for (i, offset) in (-6...0).enumerated() {
            let d = Calendar.current.date(byAdding: .day, value: offset, to: now) ?? now
            var day = DaySummary.empty(dayKey(d))
            day.prayerCount = counts[i]
            day.quranPages = Double(2 + i % 3)
            day.istighfar = 100
            day.dhikr = 33
            for (j, name) in prayerNames.enumerated() where Double(j) < counts[i] {
                day.prayers[name] = j == 2 && i % 2 == 0 ? "late" : "ontime"
            }
            week.append(day)
        }
        return BilanEntry(date: now, today: week[6], week: week, hasData: true)
    }
}

struct BilanProvider: TimelineProvider {
    func placeholder(in context: Context) -> BilanEntry { .sample }

    func getSnapshot(in context: Context, completion: @escaping (BilanEntry) -> Void) {
        let summary = SummaryStore.load()
        completion(context.isPreview && summary == nil ? .sample : BilanEntry.make(at: Date(), summary: summary))
    }

    func getTimeline(in context: Context, completion: @escaping (Timeline<BilanEntry>) -> Void) {
        let now = Date()
        let summary = SummaryStore.load()
        let calendar = Calendar.current
        let tomorrow = calendar.startOfDay(for: calendar.date(byAdding: .day, value: 1, to: now) ?? now).addingTimeInterval(60)
        // Une entrée maintenant, une autre juste après minuit pour repartir à zéro.
        let entries = [BilanEntry.make(at: now, summary: summary), BilanEntry.make(at: tomorrow, summary: summary)]
        completion(Timeline(entries: entries, policy: .after(tomorrow)))
    }
}

// MARK: - Style

enum Theme {
    static let background = Color(red: 0.047, green: 0.082, blue: 0.067) // #0c1511
    static let tile = Color(red: 0.075, green: 0.141, blue: 0.106)       // #13241b
    static let green = Color(red: 0.569, green: 0.890, blue: 0.675)      // #91e3ac
    static let gold = Color(red: 0.851, green: 0.780, blue: 0.592)       // #d9c797
    static let text = Color(red: 0.933, green: 0.965, blue: 0.933)       // #eef6ee
    static let muted = Color(red: 0.627, green: 0.706, blue: 0.647)      // #a0b4a5
    static let empty = Color.white.opacity(0.14)
}

extension View {
    /// Fond du widget : containerBackground à partir d'iOS 17, fond + marges avant.
    @ViewBuilder
    func widgetBackground(_ color: Color, padded: Bool = true) -> some View {
        if #available(iOS 17.0, *) {
            containerBackground(for: .widget) { color }
        } else {
            if padded {
                padding(16)
                    .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
                    .background(color)
            } else {
                self
            }
        }
    }
}

extension WidgetFamily {
    var isAccessory: Bool {
        switch self {
        case .accessoryCircular, .accessoryRectangular, .accessoryInline: return true
        default: return false
        }
    }
}

// MARK: - Éléments communs

/// Les 5 prières du jour : plein = à l'heure, doré = en retard, vide = non renseignée.
struct PrayerDots: View {
    let prayers: [String: String]
    var size: CGFloat = 14
    var showLabels = true
    var monochrome = false

    var body: some View {
        HStack(spacing: size * 0.5) {
            ForEach(prayerNames, id: \.self) { name in
                VStack(spacing: 3) {
                    dot(prayers[name])
                        .frame(width: size, height: size)
                    if showLabels {
                        Text(String(name.prefix(1)))
                            .font(.system(size: 9, weight: .semibold))
                            .foregroundStyle(monochrome ? Color.secondary : Theme.muted)
                    }
                }
            }
        }
    }

    @ViewBuilder
    private func dot(_ status: String?) -> some View {
        let s = status ?? ""
        if monochrome {
            switch s {
            case "ontime": Circle().fill(Color.primary)
            case "late": Circle().fill(Color.primary.opacity(0.45))
            default: Circle().stroke(Color.primary.opacity(0.6), lineWidth: 1.2)
            }
        } else {
            switch s {
            case "ontime": Circle().fill(Theme.green)
            case "late": Circle().fill(Theme.gold)
            default: Circle().fill(Theme.empty)
            }
        }
    }
}

struct StatRow: View {
    let label: String
    let value: String

    var body: some View {
        HStack(spacing: 4) {
            Text(label).foregroundStyle(Theme.muted)
            Spacer(minLength: 2)
            Text(value).foregroundStyle(Theme.text).fontWeight(.semibold)
        }
        .font(.system(size: 12))
        .lineLimit(1)
    }
}

struct EmptyStateView: View {
    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("Istiqama").font(.headline).foregroundStyle(Theme.green)
            Text("Ouvre l’app pour afficher ton bilan ici.")
                .font(.system(size: 12))
                .foregroundStyle(Theme.muted)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
    }
}

// MARK: - Widget « Aujourd'hui »

struct TodayView: View {
    @Environment(\.widgetFamily) private var family
    let entry: BilanEntry

    var body: some View {
        content.widgetBackground(family.isAccessory ? Color.clear : Theme.background, padded: !family.isAccessory)
    }

    @ViewBuilder
    private var content: some View {
        switch family {
        case .accessoryCircular: circular
        case .accessoryRectangular: rectangular
        case .accessoryInline: inline
        case .systemMedium: entry.hasData ? AnyView(medium) : AnyView(EmptyStateView())
        default: entry.hasData ? AnyView(small) : AnyView(EmptyStateView())
        }
    }

    private var t: DaySummary { entry.today }

    private var small: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack {
                Text("Aujourd’hui").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.green)
                Spacer()
                Text("\(Int(t.prayerCount))/5").font(.system(size: 13, weight: .bold)).foregroundStyle(Theme.text)
            }
            PrayerDots(prayers: t.prayers, size: 15)
            Spacer(minLength: 0)
            StatRow(label: "Coran", value: "\(fmt(t.quranPages)) p.")
            StatRow(label: "Istighfar", value: fmt(t.istighfar))
            StatRow(label: "Dhikr", value: fmt(t.dhikr))
        }
    }

    private var medium: some View {
        VStack(alignment: .leading, spacing: 10) {
            HStack(alignment: .top, spacing: 14) {
                VStack(alignment: .leading, spacing: 8) {
                    Text("Aujourd’hui").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.green)
                    PrayerDots(prayers: t.prayers, size: 18)
                    Text("\(Int(t.prayerCount))/5 prières · \(t.onTimeCount) à l’heure")
                        .font(.system(size: 11))
                        .foregroundStyle(Theme.muted)
                }
                Spacer(minLength: 0)
                VStack(alignment: .leading, spacing: 5) {
                    StatRow(label: "Coran", value: "\(fmt(t.quranPages)) p.")
                    StatRow(label: "Istighfar", value: fmt(t.istighfar))
                    StatRow(label: "Dhikr", value: fmt(t.dhikr))
                }
                .frame(width: 118)
            }
            Spacer(minLength: 0)
            Text("7 jours : \(entry.weekPrayers)/35 prières · \(fmt(entry.weekQuran)) pages de Coran")
                .font(.system(size: 11))
                .foregroundStyle(Theme.muted)
                .lineLimit(1)
                .minimumScaleFactor(0.8)
        }
    }

    private var circular: some View {
        Gauge(value: min(t.prayerCount, 5), in: 0...5) {
            Text("Salat")
        } currentValueLabel: {
            Text("\(Int(t.prayerCount))")
        }
        .gaugeStyle(.accessoryCircularCapacity)
    }

    private var rectangular: some View {
        VStack(alignment: .leading, spacing: 3) {
            Text("Prières \(Int(t.prayerCount))/5").font(.headline)
            PrayerDots(prayers: t.prayers, size: 9, showLabels: false, monochrome: true)
            Text("Coran \(fmt(t.quranPages)) p. · Dhikr \(fmt(t.dhikr))").font(.caption)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    private var inline: some View {
        Text("\(Int(t.prayerCount))/5 prières · \(fmt(t.quranPages)) p. de Coran")
    }
}

struct TodayWidget: Widget {
    let kind = "IstiqamaToday"

    var body: some WidgetConfiguration {
        StaticConfiguration(kind: kind, provider: BilanProvider()) { entry in
            TodayView(entry: entry)
                .widgetURL(URL(string: "istiqama://religion"))
        }
        .configurationDisplayName("Aujourd’hui")
        .description("Tes prières, le Coran, l’istighfar et le dhikr du jour.")
        .supportedFamilies([.systemSmall, .systemMedium, .accessoryCircular, .accessoryRectangular, .accessoryInline])
    }
}

// MARK: - Widget « Bilan de la semaine »

struct WeekView: View {
    @Environment(\.widgetFamily) private var family
    let entry: BilanEntry

    var body: some View {
        Group {
            if !entry.hasData {
                EmptyStateView()
            } else if family == .systemMedium {
                medium
            } else {
                small
            }
        }
        .widgetBackground(Theme.background)
    }

    private var small: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("7 derniers jours").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.green)
            HStack(alignment: .firstTextBaseline, spacing: 2) {
                Text("\(entry.weekPrayers)").font(.system(size: 30, weight: .bold)).foregroundStyle(Theme.text)
                Text("/35").font(.system(size: 14, weight: .semibold)).foregroundStyle(Theme.muted)
            }
            Text("prières · \(entry.weekOnTime) à l’heure").font(.system(size: 11)).foregroundStyle(Theme.muted)
            Spacer(minLength: 0)
            StatRow(label: "Coran", value: "\(fmt(entry.weekQuran)) p.")
            StatRow(label: "Dhikr", value: fmt(entry.weekDhikr))
        }
    }

    private var medium: some View {
        HStack(alignment: .top, spacing: 16) {
            VStack(alignment: .leading, spacing: 6) {
                Text("7 derniers jours").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.green)
                HStack(alignment: .firstTextBaseline, spacing: 2) {
                    Text("\(entry.weekPrayers)").font(.system(size: 28, weight: .bold)).foregroundStyle(Theme.text)
                    Text("/35 prières").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.muted)
                }
                Spacer(minLength: 0)
                StatRow(label: "Coran", value: "\(fmt(entry.weekQuran)) p.")
                StatRow(label: "Istighfar", value: fmt(entry.weekIstighfar))
                StatRow(label: "Dhikr", value: fmt(entry.weekDhikr))
            }
            .frame(width: 128)
            Spacer(minLength: 0)
            PrayerBars(week: entry.week, todayKey: entry.today.date)
        }
    }
}

/// Une barre par jour : hauteur = prières notées (sur 5).
struct PrayerBars: View {
    let week: [DaySummary]
    let todayKey: String
    let barHeight: CGFloat = 70

    var body: some View {
        HStack(alignment: .bottom, spacing: 7) {
            ForEach(week, id: \.date) { day in
                VStack(spacing: 4) {
                    ZStack(alignment: .bottom) {
                        Capsule().fill(Theme.empty).frame(width: 11, height: barHeight)
                        if day.prayerCount > 0 {
                            Capsule()
                                .fill(day.date == todayKey ? Theme.green : Theme.green.opacity(0.6))
                                .frame(width: 11, height: max(8, barHeight * CGFloat(min(day.prayerCount, 5)) / 5))
                        }
                    }
                    Text(weekdayInitial(day.date))
                        .font(.system(size: 9, weight: .semibold))
                        .foregroundStyle(day.date == todayKey ? Theme.green : Theme.muted)
                }
            }
        }
        .frame(maxHeight: .infinity, alignment: .bottom)
    }
}

struct WeekWidget: Widget {
    let kind = "IstiqamaWeek"

    var body: some WidgetConfiguration {
        StaticConfiguration(kind: kind, provider: BilanProvider()) { entry in
            WeekView(entry: entry)
                .widgetURL(URL(string: "istiqama://reports"))
        }
        .configurationDisplayName("Bilan de la semaine")
        .description("Tes prières, ta lecture du Coran et ton dhikr sur les 7 derniers jours.")
        .supportedFamilies([.systemSmall, .systemMedium])
    }
}

// MARK: - Point d'entrée de l'extension

@main
struct IstiqamaWidgets: WidgetBundle {
    var body: some Widget {
        TodayWidget()
        WeekWidget()
    }
}
