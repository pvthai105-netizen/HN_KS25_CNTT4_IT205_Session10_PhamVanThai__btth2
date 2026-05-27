# logic chương trình đầu tiên khởi tạo list chứa các bài hát trong playlist
# mỗi phần tử trong list là tên của một bài hát
# triển khai vòng lặp while True để liên tục hiển thị menu chính cho người dùng nhập lựa chọn
# kiểm tra dữ liệu nhập vào nếu rỗng hoặc không phải số nguyên hợp lệ thì thông báo lỗi và yêu cầu nhập lại
# chức năng 1 dùng để thêm bài hát vào danh sách phát
# triển khai menu con cho phép người dùng chọn thêm vào cuối danh sách hoặc chèn vào vị trí cụ thể
# nếu người dùng chọn thêm vào cuối danh sách thì nhập tên bài hát sau đó dùng append để thêm vào list
# sau khi thêm thành công hiển thị thông báo và tổng số bài hát hiện tại bằng len
# nếu người dùng chọn chèn vào vị trí cụ thể thì nhập tên bài hát và vị trí muốn chèn
# kiểm tra vị trí nhập vào có phải số nguyên hợp lệ hay không bằng isdigit
# sau đó ép kiểu int rồi kiểm tra vị trí phải lớn hơn 0 và không vượt quá độ dài list + 1
# nếu hợp lệ thì dùng insert(index, value) để chèn bài hát vào đúng vị trí
# do người dùng nhập vị trí bắt đầu từ 1 nên cần trừ đi 1 để đúng index trong python
# chức năng 2 dùng để hiển thị toàn bộ danh sách phát hiện tại
# trước tiên kiểm tra nếu playlist rỗng thì thông báo "Danh sách phát hiện đang trống!"
# nếu có dữ liệu thì dùng for kết hợp enumerate để hiển thị từng bài hát theo số thứ tự
# cuối danh sách hiển thị tổng số bài hát hiện có trong playlist
# chức năng 3 dùng để xóa bài hát khỏi danh sách phát
# trước tiên kiểm tra nếu playlist rỗng thì thông báo danh sách phát hiện đang trống
# triển khai menu con cho phép người dùng chọn xóa theo tên bài hát hoặc xóa theo số thứ tự
# nếu chọn xóa theo tên thì nhập tên bài hát sau đó kiểm tra bài hát có tồn tại trong list hay không bằng in
# nếu tồn tại thì dùng remove để xóa và hiển thị thông báo đã xóa thành công
# nếu không tồn tại thì thông báo không tìm thấy bài hát trong danh sách phát
# nếu chọn xóa theo số thứ tự thì nhập vị trí muốn xóa
# kiểm tra dữ liệu nhập vào có phải số nguyên hợp lệ hay không bằng isdigit
# sau đó ép kiểu int rồi kiểm tra vị trí có nằm trong phạm vi hợp lệ của list hay không
# nếu hợp lệ thì dùng pop(index) để xóa bài hát và hiển thị tên bài hát vừa xóa
# chức năng 4 dùng để sắp xếp và trích xuất danh sách phát
# trước tiên kiểm tra nếu playlist rỗng thì thông báo danh sách phát hiện đang trống
# triển khai menu con gồm sắp xếp playlist theo bảng chữ cái A-Z và hiển thị 3 bài hát đầu tiên
# nếu chọn sắp xếp thì dùng sort() để sắp xếp trực tiếp list theo alphabet sau đó hiển thị playlist mới
# nếu chọn hiển thị 3 bài hát đầu tiên thì dùng slicing [:3] để lấy 3 phần tử đầu tiên trong list
# sau đó dùng vòng lặp for để hiển thị danh sách bài hát được trích xuất
# chức năng 5 dùng để thoát chương trình bằng break
# khi thoát hiển thị thông báo cảm ơn người dùng đã sử dụng dịch vụ và kết thúc chương trình

playlist = []

while True:

    choose = input('''
========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
================================================
Nhập lựa chọn của bạn: ''').strip()

    if not choose.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
        continue

    match choose:
        case "1":
            while True:
                add_choose = input('''
--- THÊM BÀI HÁT ---
1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể
Nhập lựa chọn: ''').strip()
                if not add_choose.isdigit():
                    print("Lựa chọn không hợp lệ!")
                    continue
                match add_choose:
                    case "1":
                        song_name = input("Nhập tên bài hát: ").strip()
                        if song_name == "":
                            print("Tên bài hát không được để trống!")
                            continue
                        playlist.append(song_name)
                        print(f"Đã thêm bài hát [{song_name}] vào danh sách.")
                        print(f"Tổng số bài hát hiện tại: {len(playlist)}")
                        break

                    case "2":
                        song_name = input("Nhập tên bài hát: ").strip()
                        if song_name == "":
                            print("Tên bài hát không được để trống!")
                            continue

                        index = input("Nhập vị trí muốn chèn: ").strip()
                        if not index.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue

                        index = int(index)
                        if index < 1 or index > len(playlist) + 1:
                            print("Vị trí không hợp lệ!")
                            continue

                        playlist.insert(index - 1, song_name)
                        print(f"Đã chèn bài hát [{song_name}] vào vị trí {index}.")
                        print(f"Tổng số bài hát hiện tại: {len(playlist)}")
                        break

                    case _:
                        print("Lựa chọn không hợp lệ!")
        case "2":
            if not playlist:
                print("Danh sách phát hiện đang trống!")

            else:
                print("\n--- DANH SÁCH PHÁT ---")
                for i, song in enumerate(playlist):
                    print(f"{i+1}. {song}")
                print(f"\nTổng số bài hát: {len(playlist)}")
        case "3":
            if not playlist:
                print("Danh sách phát hiện đang trống!")
            else:
                while True:
                    delete_choose = input('''
--- XÓA BÀI HÁT ---
1. Xóa theo tên bài hát
2. Xóa theo số thứ tự
Nhập lựa chọn: ''').strip()
                    if not delete_choose.isdigit():
                        print("Lựa chọn không hợp lệ!")
                        continue
                    match delete_choose:
                        case "1":
                            song_name = input("Nhập tên bài hát cần xóa: ").strip()
                            if song_name in playlist:
                                playlist.remove(song_name)
                                print(f"Đã xóa bài hát [{song_name}] khỏi danh sách.")
                            else:
                                print("Không tìm thấy bài hát trong danh sách phát.")
                            break

                        case "2":
                            delete_index = input("Nhập số thứ tự bài hát cần xóa: ").strip()
                            if not delete_index.isdigit():
                                print("Vị trí không hợp lệ!")
                                continue

                            delete_index = int(delete_index)
                            if delete_index < 1 or delete_index > len(playlist):
                                print("Vị trí không hợp lệ!")
                                continue

                            deleted_song = playlist.pop(delete_index - 1)
                            print(f"Đã xóa bài hát [{deleted_song}] khỏi danh sách.")
                            break

                        case _:
                            print("Lựa chọn không hợp lệ!")

        case "4":
            if not playlist:
                print("Danh sách phát hiện đang trống!")

            else:
                while True:
                    sort_choose = input('''
--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên
Nhập lựa chọn: ''').strip()
                    if not sort_choose.isdigit():
                        print("Lựa chọn không hợp lệ!")
                        continue
                    match sort_choose:
                        case "1":
                            playlist.sort()
                            print("\nĐã sắp xếp playlist thành công.")

                            for i, song in enumerate(playlist):
                                print(f"{i+1}. {song}")
                            break

                        case "2":
                            print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                            first_three = playlist[:3]
                            for i, song in enumerate(first_three):
                                print(f"{i+1}. {song}")
                            break

                        case _:
                            print("Lựa chọn không hợp lệ!")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")

