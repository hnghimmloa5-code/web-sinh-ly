#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <unordered_set>
#include <algorithm>
#include "httplib.h"
#include "json.hpp"

using json = nlohmann::json;

// Hàm chuẩn hóa chuỗi để tự động lọc câu hỏi trùng lặp giữa các file tài liệu
std::string normalizeText(const std::string& text) {
    std::string res;
    for (unsigned char c : text) {
        if (!std::isspace(c) && !std::ispunct(c)) {
            res += std::tolower(c);
        }
    }
    return res;
}

std::string readFile(const std::string& path) {
    std::ifstream file(path, std::ios::binary);
    if (!file.is_open()) return "";
    return std::string((std::istreambuf_iterator<char>(file)), std::istreambuf_iterator<char>());
}

int main() {
    httplib::Server svr;

    // Phục vụ các file Frontend
    svr.Get("/", [](const httplib::Request&, httplib::Response& res) {
        res.set_content(readFile("index.html"), "text/html; charset=utf-8");
    });

    svr.Get("/style.css", [](const httplib::Request&, httplib::Response& res) {
        res.set_content(readFile("style.css"), "text/css; charset=utf-8");
    });

    svr.Get("/app.js", [](const httplib::Request&, httplib::Response& res) {
        res.set_content(readFile("app.js"), "application/javascript; charset=utf-8");
    });

    // API cung cấp danh sách câu hỏi đã lọc trùng lặp và lọc theo chuyên đề
    svr.Get("/api/questions", [](const httplib::Request& req, httplib::Response& res) {
        std::ifstream f("questions.json");
        if (!f.is_open()) {
            res.status = 500;
            res.set_content("{\"error\": \"Khong tim thay file questions.json\"}", "application/json; charset=utf-8");
            return;
        }

        json rawData;
        try {
            f >> rawData;
        } catch (const std::exception& e) {
            res.status = 500;
            res.set_content("{\"error\": \"Loi cu phap JSON\"}", "application/json; charset=utf-8");
            return;
        }

        json uniqueQuestions = json::array();
        std::unordered_set<std::string> seenQuestions;
        std::string filterChapter = req.has_param("chapter") ? req.get_param_value("chapter") : "ALL";

        for (const auto& item : rawData) {
            if (!item.contains("question")) continue;
            std::string normQ = normalizeText(item["question"].get<std::string>());
            
            if (seenQuestions.find(normQ) != seenQuestions.end()) {
                continue; // Bỏ qua câu trùng
            }
            seenQuestions.insert(normQ);

            if (filterChapter == "ALL" || (item.contains("chapter") && item["chapter"] == filterChapter)) {
                uniqueQuestions.push_back(item);
            }
        }

        res.set_content(uniqueQuestions.dump(), "application/json; charset=utf-8");
    });

    // API thêm câu hỏi mới trực tiếp từ giao diện hoặc công cụ nạp dữ liệu
    svr.Post("/api/add-question", [](const httplib::Request& req, httplib::Response& res) {
        try {
            json newQ = json::parse(req.body);
            std::ifstream fIn("questions.json");
            json data = json::array();
            if (fIn.is_open()) {
                fIn >> data;
                fIn.close();
            }
            data.push_back(newQ);
            std::ofstream fOut("questions.json");
            fOut << data.dump(2);
            res.set_content("{\"status\": \"ok\"}", "application/json; charset=utf-8");
        } catch (...) {
            res.status = 400;
            res.set_content("{\"error\": \"Du lieu khong hop le\"}", "application/json; charset=utf-8");
        }
    });

    std::cout << "====================================================\n";
    std::cout << "  PhysioMaster - He thong Trac nghiem Sinh ly Y khoa\n";
    std::cout << "  Truy cap trinh duyet tai: http://localhost:8080\n";
    std::cout << "====================================================\n";

    svr.listen("0.0.0.0", 8080);
    return 0;
}
