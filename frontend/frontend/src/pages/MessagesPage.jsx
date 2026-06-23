import { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import { useAuth } from '../auth';
import { api } from '../api';
import { Search, Image, Paperclip, Smile, MoreVertical, Send, ArrowLeft } from 'lucide-react';

export default function MessagesPage() {
  const { user } = useAuth();
  const location = useLocation();
  const [conversations, setConversations] = useState([]);
  const [selectedChat, setSelectedChat] = useState(null);
  const [messages, setMessages] = useState([]);
  const [newMessage, setNewMessage] = useState('');
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(false);

  useEffect(() => {
    loadChats();
  }, []);

  useEffect(() => {
    const chatId = location.state?.chatId;
    if (chatId && conversations.length > 0) {
      const chat = conversations.find((c) => c.id === chatId);
      if (chat) {
        setSelectedChat(chat);
        window.history.replaceState({}, '');
      }
    }
  }, [conversations, location.state]);

  useEffect(() => {
    if (selectedChat) {
      loadMessages(selectedChat.id);
    }
  }, [selectedChat]);

  const loadChats = async () => {
    setLoading(true);
    try {
      const data = await api.getChats();
      setConversations(data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const loadMessages = async (chatId) => {
    try {
      const data = await api.getChatMessages(chatId);
      setMessages(data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!newMessage.trim() || !selectedChat) return;
    setSending(true);
    try {
      const msg = await api.sendMessage(selectedChat.id, newMessage);
      setMessages([...messages, msg]);
      setNewMessage('');
      // Update conversation list to show latest message
      setConversations(prev => prev.map(c => c.id === selectedChat.id ? { ...c, last_message: { content: newMessage, sender: user.username, created_at: new Date() }, unread_count: 0 } : c));
    } catch (err) {
      console.error(err);
    } finally {
      setSending(false);
    }
  };

  const getChatName = (chat) => {
    if (user.role === 'client') {
      return `${chat.hairdresser_details?.first_name || chat.hairdresser_details?.username} @ ${chat.salon_details?.name}`;
    }
    return `${chat.client_details?.first_name || chat.client_details?.username} @ ${chat.salon_details?.name}`;
  };

  const getChatAvatar = (chat) => {
    if (user.role === 'client') {
      return (chat.hairdresser_details?.first_name?.charAt(0) || chat.hairdresser_details?.username?.charAt(0) || '?');
    }
    return (chat.client_details?.first_name?.charAt(0) || chat.client_details?.username?.charAt(0) || '?');
  };

  return (
    <div className="chats-page">
      {!selectedChat ? (
        <>
          <header className="page-header">
            <h1>Messages</h1>
            <p>Stay in touch with your stylists</p>
          </header>

          <div className="search-bar">
            <Search size={18} className="search-icon" />
            <input type="text" placeholder="Search messages..." className="search-input" />
          </div>

          {loading ? (
            <div className="page-loading">Loading conversations...</div>
          ) : conversations.length === 0 ? (
            <div className="empty-state">
              <p>No conversations yet. Book an appointment to start chatting!</p>
            </div>
          ) : (
            <div className="conversations-list">
              {conversations.map((chat, idx) => (
                <div
                  key={chat.id}
                  className={`conversation-card card ${chat.unread_count > 0 ? 'conv-unread' : ''}`}
                  onClick={() => setSelectedChat(chat)}
                  style={{ animationDelay: `${idx * 0.04}s` }}
                >
                  <div className="conv-avatar">{getChatAvatar(chat)}</div>
                  <div className="conv-content">
                    <div className="conv-row1">
                      <h4>{getChatName(chat)}</h4>
                      <span className="conv-time">
                        {chat.last_message ? new Date(chat.last_message.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : ''}
                      </span>
                    </div>
                    <p className="conv-preview">
                      {chat.last_message ? `${chat.last_message.sender}: ${chat.last_message.content}` : 'No messages yet'}
                    </p>
                  </div>
                  {chat.unread_count > 0 && <div className="conv-dot" />}
                </div>
              ))}
            </div>
          )}
        </>
      ) : (
        <div className="chat-view animate-fade-in">
          <div className="chat-header">
            <button className="btn btn-ghost" onClick={() => setSelectedChat(null)}>
              <ArrowLeft size={20} />
            </button>
            <div style={{ flex: 1, textAlign: 'center' }}>
              <h2 style={{ fontSize: '16px', fontWeight: 600 }}>{getChatName(selectedChat)}</h2>
              <p style={{ fontSize: '12px', color: 'var(--text-tertiary)' }}>
                {selectedChat.salon_details?.name}
              </p>
            </div>
            <button className="btn btn-ghost btn-sm">
              <MoreVertical size={18} />
            </button>
          </div>

          <div className="chat-messages">
            {messages.length === 0 ? (
              <div className="empty-chat-state">
                <div className="empty-chat-avatar">{getChatAvatar(selectedChat)}</div>
                <p>Start the conversation</p>
              </div>
            ) : (
              messages.map((msg) => {
                const isMe = msg.sender === user.id;
                return (
                  <div key={msg.id} className={`message-bubble ${isMe ? 'message-mine' : 'message-theirs'}`}>
                    <div className="message-sender">{msg.sender_details?.first_name || msg.sender}</div>
                    <div className="message-content">{msg.content}</div>
                    <div className="message-time">{new Date(msg.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</div>
                  </div>
                );
              })
            )}
          </div>

          <form className="chat-input-bar" onSubmit={handleSendMessage}>
            <button type="button" className="btn btn-ghost btn-sm"><Image size={20} /></button>
            <button type="button" className="btn btn-ghost btn-sm"><Paperclip size={20} /></button>
            <input
              type="text"
              placeholder="Type a message..."
              className="chat-input"
              value={newMessage}
              onChange={(e) => setNewMessage(e.target.value)}
            />
            <button type="button" className="btn btn-ghost btn-sm"><Smile size={20} /></button>
            <button type="submit" className="btn btn-primary btn-sm" disabled={sending || !newMessage.trim()}>
              <Send size={16} />
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
