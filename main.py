import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# スコープを設定します。これにより、スクリプトがGoogle Driveにアクセスできる範囲を定義します。
# 読み取り/書き込み権限が必要です。
SCOPES = ['https://www.googleapis.com/auth/drive']

def upload_to_drive(file_path):
    """
    指定されたファイルをGoogle Driveにアップロードします。
    """
    creds = None
    # token.json は、ユーザーのアクセスおよびリフレッシュトークンを保存します。
    # 承認フローが初めて完了したときに自動的に作成されます。
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # 既存の認証情報がないか、無効な場合は、ユーザーにログインを促します。
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # 次回のために認証情報を保存します。
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        service = build('drive', 'v3', credentials=creds)

        # ファイルのメタデータを作成します。
        file_name = os.path.basename(file_path)
        file_metadata = {'name': file_name}

        # MediaFileUpload オブジェクトを作成します。
        media = MediaFileUpload(file_path, resumable=True)

        # ファイルをアップロードします。
        file = service.files().create(body=file_metadata, media_body=media, fields='id').execute()

        print(f"ファイル '{file_name}' がGoogle Driveにアップロードされました。ファイルID: {file.get('id')}")
        return file.get('id')

    except Exception as e:
        print(f"ファイルのアップロード中にエラーが発生しました: {e}")
        return None

if __name__ == '__main__':
    # アップロードしたいファイルのパスを指定してください。
    # 例: current_directory/my_document.pdf
    # または: C:/Users/YourUser/Documents/my_image.png (Windows)
    # または: /home/youruser/documents/my_spreadsheet.xlsx (Linux/macOS)
    
    # ここをアップロードしたいファイルのパスに置き換えてください
    file_to_upload = '../../uploads/ykominami_repos.csv' 

    # テスト用にファイルを作成
    if not os.path.exists(file_to_upload):
        with open(file_to_upload, 'w') as f:
            f.write("これはテストファイルです。")
        print(f"'{file_to_upload}' を作成しました。")

    print(f"ファイル '{file_to_upload}' をGoogle Driveにアップロードします...")
    uploaded_file_id = upload_to_drive(file_to_upload)

    if uploaded_file_id:
        print(f"アップロード成功！ファイルID: {uploaded_file_id}")
    else:
        print("アップロードに失敗しました。")