# ChangeLog

## 1.0.0 (09/22/2026)

**Breaking changes**
- The following operations changed signature on `FeedClient`:
| Operation | Previous signature | New signature |
| --- | --- | --- |
| `upload_file` | `upload_file(str task_id, MultipartBody[bytes] body, Optional[str] access_token, Optional[RequestOptions] request_options)` | `upload_file(str task_id, bytes body, Optional[str] access_token, Optional[RequestOptions] request_options)` |
- The following operations changed signature on `MediaClient`:
| Operation | Previous signature | New signature |
| --- | --- | --- |
| `create_image_from_file` | `create_image_from_file(Optional[str] access_token, Optional[RequestOptions] request_options)` | `create_image_from_file(bytes body, Optional[str] access_token, Optional[RequestOptions] request_options)` |
| `upload_document` | `upload_document(str document_id, Optional[str] access_token, Optional[RequestOptions] request_options)` | `upload_document(str document_id, bytes body, Optional[str] access_token, Optional[RequestOptions] request_options)` |
| `upload_video` | `upload_video(str video_id, bytes body, Optional[str] access_token, Optional[RequestOptions] request_options)` | `upload_video(str video_id, bytes body, Optional[str] content_length, Optional[str] content_range, Optional[str] access_token, Optional[RequestOptions] request_options)` |

- The following operations were added to `InventoryClient`:
  - `create_inventory_location`
  - `delete_inventory_location`
